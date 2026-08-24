# AI Research Agent

A safe, student-friendly AI-agent prototype showing tool selection and tool execution.

## Tools
- Calculator
- Local knowledge search

## Why this design?
The agent is intentionally deterministic and safe for a portfolio project.
It demonstrates the core agent loop:

User request -> intent detection -> tool selection -> tool execution -> result.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Production upgrade
The deterministic planner can be replaced by OpenAI/Gemini tool calling.
Tools should remain allow-listed and validated by the backend.
