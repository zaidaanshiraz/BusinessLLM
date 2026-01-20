# src/multi_agent_orchestrator.py
import sys
import os
import json
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

# Ensure project root is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

console = Console()

# Import agents (they themselves add root path if needed)
from src.agents.researcher_agent import ResearcherAgent
from src.agents.finance_agent import FinanceAgent
from src.agents.marketing_agent import MarketingAgent
from src.agents.operations_agent import OperationsAgent
from src.agents.ceo_agent import CEOAgent
from src.utils.tracing import start_run, log_step

# Optional: simple file-based cache for identical queries
CACHE_DIR = "logs/cache"
os.makedirs(CACHE_DIR, exist_ok=True)

def cache_get(query):
    key = str(abs(hash(query)))  # simple hash key
    p = os.path.join(CACHE_DIR, f"{key}.json")
    if os.path.exists(p):
        try:
            return json.load(open(p, "r", encoding="utf-8"))
        except:
            return None
    return None

def cache_set(query, payload):
    key = str(abs(hash(query)))
    p = os.path.join(CACHE_DIR, f"{key}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

def orchestrate(query, finance_assumptions=None, use_cache=True, persona="Business Assistant"):
    run_id = str(abs(hash(query + str(datetime.utcnow().timestamp()))))
    meta = {"query": query, "assumptions": finance_assumptions, "persona": persona}
    start_run(run_id, meta=meta)
    
    console.print(Panel(f"[bold cyan]Multi-Agent Orchestration[/bold cyan]\n{query}\n[dim]Run ID: {run_id}[/dim]"))

    if use_cache:
        cached = cache_get(query)
        if cached:
            console.print("[green]Loaded result from cache.[/green]")
            console.print(Panel(Markdown(cached.get("final", "")), title="[bold green]Final (cached)[/bold green]"))
            return cached

    # Initialize agents
    researcher = ResearcherAgent(k=6)
    finance = FinanceAgent()
    marketing = MarketingAgent()
    operations = OperationsAgent()
    ceo = CEOAgent()

    # 1) Researcher: retrieve + summarize
    console.print("[bold blue]1) Researcher: fetching and summarizing evidence...[/bold blue]")
    research_out = researcher.run(query, run_id=run_id, persona=persona)
    evidence_summary = research_out.get("summary", "")
    raw_docs = research_out.get("docs", [])

    console.print(Panel(evidence_summary[:1500], title="Evidence Summary (truncated)"))

    # 2) Finance: pricing and ROI analysis
    console.print("[bold blue]2) Finance: performing financial analysis...[/bold blue]")
    finance_notes = finance.run(query, evidence_summary, assumptions=finance_assumptions or {}, run_id=run_id, persona=persona)
    console.print(Panel(finance_notes[:1200], title="Finance Notes (truncated)"))

    # 3) Marketing: GTM, positioning, messaging
    console.print("[bold blue]3) Marketing: generating segmentation & GTM...[/bold blue]")
    marketing_notes = marketing.run(query, evidence_summary, run_id=run_id, persona=persona)
    console.print(Panel(marketing_notes[:1200], title="Marketing Notes (truncated)"))

    # 4) Operations: process & scalability recommendations
    console.print("[bold blue]4) Operations: analyzing scalability & ops...[/bold blue]")
    operations_notes = operations.run(query, evidence_summary, run_id=run_id, persona=persona)
    console.print(Panel(operations_notes[:1200], title="Operations Notes (truncated)"))

    # 5) CEO: final synthesis & action plan
    console.print("[bold blue]5) CEO: synthesizing final recommendation...[/bold blue]")
    final_reco = ceo.run(query, evidence_summary, finance_notes, run_id=run_id, persona=persona)

    console.print(Panel(final_reco, title="[bold magenta]Final Recommendation[/bold magenta]"))

    # Aggregate result (structured)
    result = {
        "run_id": run_id,
        "query": query,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "evidence_summary": evidence_summary,
        "finance_notes": finance_notes,
        "marketing_notes": marketing_notes,
        "operations_notes": operations_notes,
        "final": final_reco,
    }

    # Save a human-readable log
    logs_dir = "logs"
    os.makedirs(logs_dir, exist_ok=True)
    safe_name = run_id
    log_path = os.path.join(logs_dir, f"run_{safe_name}.json")
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    # Cache result for faster repeated queries
    cache_set(query, result)

    return result

if __name__ == "__main__":
    # Example: change this to try different queries
    q = "How should a B2B SaaS startup price an entry-level plan for SMBs?"
    out = orchestrate(q, finance_assumptions={"cost_per_user_month": 5, "target_margin_pct": "25%"}, use_cache=True)
    # print summary of final
    console.print("\n[bold green]Orchestration finished. Final recommendation (first 400 chars):[/bold green]")
    console.print(out["final"][:400])
