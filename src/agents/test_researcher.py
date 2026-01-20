import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.agents.researcher_agent import ResearcherAgent

if __name__ == "__main__":
    agent = ResearcherAgent(k=5)
    out = agent.run("Explain pricing strategies for SaaS products")

    print("\n=== SUMMARY ===\n")
    print(out["summary"][:1500])

    print("\n=== RAW DOC PREVIEW ===\n")
    for d in out["docs"]:
        print(f"{d.metadata.get('source')} | chunk {d.metadata.get('chunk')}")
        print(d.page_content[:300])
        print("---\n")
