# src/api/server.py

import sys
import os

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from fastapi import FastAPI
from pydantic import BaseModel
from src.multi_agent_orchestrator import orchestrate

app = FastAPI(
    title="Business Multi-Agent API",
    description="Local API for MBA-level Business Intelligence using Multi-Agent LLM",
    version="1.0"
)

# Request schema
class QueryRequest(BaseModel):
    query: str
    cost: float | None = None
    margin: str | None = None

@app.get("/")
def root():
    return {"message": "Business Multi-Agent LLM API is running!"}

@app.post("/analyze")
def analyze(req: QueryRequest):
    assumptions = {}

    if req.cost:
        assumptions["cost_per_user_month"] = req.cost
    if req.margin:
        assumptions["target_margin_pct"] = req.margin

    result = orchestrate(req.query, assumptions, use_cache=True)

    return {
        "query": req.query,
        "final": result["final"],
        "research": result["evidence_summary"],
        "finance": result["finance_notes"],
        "marketing": result["marketing_notes"],
        "operations": result["operations_notes"],
    }
