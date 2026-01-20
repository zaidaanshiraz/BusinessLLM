# src/agents/ceo_agent.py

import sys
import os

# add project root so imports work
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.rag.models import get_llm, llm_invoke_and_trace


class CEOAgent:
    def __init__(self):
        self.llm = get_llm()

    def run(self, query, evidence_summary, finance_notes, run_id=None, persona="Business Assistant"):
        """
        The CEO Agent synthesizes the final strategic answer using:
        - User question
        - Researcher summary
        - Finance agent notes
        """

        persona_hint = f"[Adopt the perspective of: {persona}]" if persona != "Business Assistant" else ""
        
        prompt = f"""
You are a CEO-level strategist with deep expertise in: {persona_hint}

- Product strategy
- Go-to-market
- Competitive positioning
- Pricing decisions
- Business model design
- MBA-level reasoning

### USER QUESTION:
{query}

### EVIDENCE SUMMARY (From Research Agent):
{evidence_summary}

### FINANCE ANALYSIS (From Finance Agent):
{finance_notes}

### TASK:
Produce a final strategic recommendation that includes:

1. **High-level Strategic Recommendation**  
   (3–5 concise bullet points)

2. **Action Plan**  
   Provide 3–5 executable steps with role ownership  
   (e.g., Product team, Marketing, Finance, CEO)

3. **Risk Assessment**  
   List major risks, assumptions, and unknowns

Write clearly, concisely, and professionally like a CEO advising a startup founder.
"""

        return llm_invoke_and_trace(prompt, agent_name="CEOAgent", run_id=run_id)
