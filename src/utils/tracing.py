# src/utils/tracing.py
import os
import json
from datetime import datetime

TRACE_DIR = "logs/traces"
os.makedirs(TRACE_DIR, exist_ok=True)

def start_run(run_id, meta=None):
    path = os.path.join(TRACE_DIR, f"{run_id}.json")
    payload = {
        "run_id": run_id,
        "meta": meta or {},
        "created_at": datetime.utcnow().isoformat() + "Z",
        "steps": []
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    return path

def log_step(run_id, agent, prompt, response, extra=None):
    path = os.path.join(TRACE_DIR, f"{run_id}.json")
    if not os.path.exists(path):
        start_run(run_id)
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except:
        data = {"run_id": run_id, "created_at": datetime.utcnow().isoformat() + "Z", "steps": []}

    step = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "agent": agent,
        "prompt": prompt,
        "response": response,
        "extra": extra or {}
    }
    data["steps"].append(step)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_trace(run_id):
    path = os.path.join(TRACE_DIR, f"{run_id}.json")
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def list_traces(limit=50):
    files = sorted(os.listdir(TRACE_DIR), reverse=True)[:limit]
    runs = []
    for fn in files:
        if fn.endswith(".json"):
            try:
                with open(os.path.join(TRACE_DIR, fn), "r", encoding="utf-8") as f:
                    meta = json.load(f)
                    runs.append({"run_id": meta.get("run_id"), "created_at": meta.get("created_at")})
            except:
                continue
    return runs
