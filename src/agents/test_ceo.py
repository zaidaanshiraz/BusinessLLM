import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.agents.researcher_agent import ResearcherAgent
from src.agents.finance_agent import FinanceAgent
from src.agents.ceo_agent import CEOAgent

if __name__ == "__main__":
    query = "How should a SaaS startup price an entry-level subscription plan?"

    # 1. Researcher
    researcher = ResearcherAgent(k=5)
    research_out = researcher.run(query)

    # 2. Finance
    finance = FinanceAgent()
    finance_out = finance.run(
        query,
        research_out["summary"],
        assumptions={"cost_per_user_month": 5}
    )

    # 3. CEO
    ceo = CEOAgent()
    final = ceo.run(query, research_out["summary"], finance_out)

    print("\n=== CEO FINAL RECOMMENDATION ===\n")
    print(final)
