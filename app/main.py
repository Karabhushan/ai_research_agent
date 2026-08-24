from fastapi import FastAPI, HTTPException
from app.agent import ResearchAgent

app=FastAPI(title="AI Research Agent",version="1.0.0")
agent=ResearchAgent()

@app.get("/health")
def health():
    return {"status":"ok","tools":agent.tool_names()}

@app.post("/api/research")
def research(payload: dict):
    question=str(payload.get("question","")).strip()
    if not question: raise HTTPException(400,"Question is required.")
    try:
        return agent.run(question)
    except Exception as exc:
        raise HTTPException(500,str(exc))
