import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.agents.finance_agent import FinanceAgent
from src.agents.researcher_agent import ResearcherAgent

if __name__ == "__main__":
    query = "How should a SaaS startup price an entry-level plan?"
    
    # get evidence from ResearchAgent
    researcher = ResearcherAgent(k=5)
    res = researcher.run(query)
    
    finance = FinanceAgent()
    out = finance.run(query, res["summary"], assumptions={
        "cost_per_user_month": 5,
        "target_margin_pct": "20–40%",
    })

    print("\n=== FINANCE OUTPUT ===\n")
    print(out)
