from langchain_community.llms import Ollama
from typing import Optional
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.utils.tracing import log_step

def get_llm():
    return Ollama(model="mistral")

def llm_invoke_and_trace(prompt: str, agent_name: str, run_id: Optional[str] = None, model_kwargs: dict = None):
    """
    Calls the LLM (invoke) and logs prompt+response to trace if run_id provided.
    Returns the LLM response string.
    """
    llm = get_llm()
    # prefer invoke() to avoid deprecation warnings if available
    try:
        if model_kwargs:
            resp = llm.invoke(prompt, **model_kwargs)
        else:
            resp = llm.invoke(prompt)
    except Exception:
        # fallback to call
        resp = llm(prompt)

    # ensure resp is str
    if isinstance(resp, dict) and "text" in resp:
        # some wrappers return dicts
        text = resp["text"]
    else:
        text = str(resp)

    # Log to trace if run_id provided
    if run_id:
        try:
            log_step(run_id, agent_name, prompt, text)
        except Exception:
            # avoid crash if tracing fails
            pass

    return text
