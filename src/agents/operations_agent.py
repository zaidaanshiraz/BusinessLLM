# src/agents/operations_agent.py

import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.rag.models import get_llm, llm_invoke_and_trace

class OperationsAgent:
    def __init__(self):
        self.llm = get_llm()

    def run(self, query, evidence_summary, run_id=None, persona="Business Assistant"):
        """
        Provides operational insights:
        - process optimization
        - resource readiness
        - fulfillment and delivery
        - internal capacity planning
        """

        persona_hint = f"[Adopt the perspective of: {persona}]" if persona != "Business Assistant" else ""
        
        prompt = f"""
You are an Operations & Process Optimization Expert (MBA-level).
Focus on execution, scalability, resources, and workflow clarity. {persona_hint}

### USER QUESTION:
{query}

### EVIDENCE SUMMARY (from Research Agent):
{evidence_summary}

### TASK:
Provide an operations analysis with:

1. **Operational Bottlenecks**  
   Identify weak points and capacity issues.

2. **Process Improvements**  
   Suggest workflow changes, automation, or outsourcing.

3. **Scalability Recommendations**  
   How to grow without breaking operations.

4. **Resource & Team Planning**  
   Key roles needed, tools, SOPs.

5. **Risks & Constraints**

Keep the tone practical and execution-focused.
"""
        return llm_invoke_and_trace(prompt, agent_name="OperationsAgent", run_id=run_id)
