# src/agents/marketing_agent.py

import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.rag.models import get_llm, llm_invoke_and_trace

class MarketingAgent:
    def __init__(self):
        self.llm = get_llm()

    def run(self, query, evidence_summary, run_id=None, persona="Business Assistant"):
        """
        Provides structured marketing insights:
        - positioning
        - segmentation
        - product messaging
        - GTM strategy (4Ps / STP)
        """

        persona_hint = f"[Adopt the perspective of: {persona}]" if persona != "Business Assistant" else ""
        
        prompt = f"""
You are a senior Marketing Strategist with MBA-level expertise
in STP, 4Ps, competitive positioning, and go-to-market planning. {persona_hint}

### USER QUESTION:
{query}

### EVIDENCE SUMMARY (from Research Agent):
{evidence_summary}

### TASK:
Provide a marketing analysis with:

1. **Target Segments (STP model)**  
   - Segmentation (S)  
   - Targeting (T)  
   - Positioning (P)

2. **GTM Strategy (4Ps)**  
   - Product  
   - Price  
   - Place (channels)  
   - Promotion

3. **Messaging & Differentiation**  
   - Key messages  
   - Why customers should care  
   - Competitive angle

4. **Risks & Assumptions**

Make the output concise, structured, and professional.
"""
        return llm_invoke_and_trace(prompt, agent_name="MarketingAgent", run_id=run_id)
