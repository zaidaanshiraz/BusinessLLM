# src/rag/summarizer.py

from ..rag.models import get_llm, llm_invoke_and_trace

class EvidenceSummarizer:
    def __init__(self):
        self.llm = get_llm()

    def summarize(self, docs, max_chunks=5, run_id=None, persona="Business Assistant"):
        """
        Summarize retrieved documents into a clean, short evidence summary.
        """
        # Limit to top N chunks to avoid huge prompts
        docs = docs[:max_chunks]

        context = ""
        for d in docs:
            src = d.metadata.get("source", "unknown")
            chunk = d.metadata.get("chunk", "-")
            snippet = d.page_content[:1000]

            context += f"[Source: {src} | Chunk {chunk}]\n{snippet}\n\n---\n\n"

        persona_hint = f"[Adopt the perspective of: {persona}]" if persona != "Business Assistant" else ""
        
        prompt = f"""
You are a concise MBA-level researcher. {persona_hint}

Summarize the key business insights from the context below.
Rules:
- Only use information from the context.
- No hallucination.
- Produce a 5–10 sentence summary.
- Highlight the most important concepts, frameworks, or definitions.

CONTEXT:
{context}

FINAL SUMMARY:
"""

        return llm_invoke_and_trace(prompt, agent_name="ResearcherAgent", run_id=run_id)
