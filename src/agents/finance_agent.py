# src/agents/finance_agent.py

import sys
import os

# add project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.rag.models import get_llm, llm_invoke_and_trace


class FinanceAgent:
    def __init__(self):
        self.llm = get_llm()

    def run(self, query, evidence_summary, assumptions=None, run_id=None, persona="Business Assistant"):
        """
        Produce a structured financial analysis using RAG-summarized evidence.
        """

        assumptions_text = ""
        if assumptions:
            if isinstance(assumptions, dict):
                assumptions_text = "\n".join([f"- {k}: {v}" for k, v in assumptions.items()])
            else:
                assumptions_text = str(assumptions)

        persona_hint = f"[Adopt the perspective of: {persona}]" if persona != "Business Assistant" else ""
        
        prompt = f"""
You are a corporate finance analyst (MBA-level). {persona_hint}

User Question:
{query}

Evidence Summary (from ResearchAgent):
{evidence_summary}

Assumptions (user-provided or default):
{assumptions_text}

Your tasks:
1. Extract any financial or pricing insights present in the RAG summary.
2. Propose 3 pricing options (Basic, Standard, Premium) with reasoning.
3. Provide a rough ROI estimate (qualitative or quantitative if possible).
4. Identify missing data required for precise calculation.
5. Keep the answer structured, concise, and business-professional.

Return clear sections:
- Key Financial Insights
- Pricing Options
- ROI Estimate
- Missing Data / Risks
"""

        return llm_invoke_and_trace(prompt, agent_name="FinanceAgent", run_id=run_id)
