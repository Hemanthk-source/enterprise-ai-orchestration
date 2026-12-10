# Enterprise AI Orchestration (base project)

Request -> API -> Orchestrator -> HR / Finance / IT / General agents -> LLM -> Audit log

## Run
    python -m venv venv
    source venv/bin/activate        # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Open http://127.0.0.1:8000/docs. Send the header `x-api-key: dev-key`.

It runs offline with mock replies. For real replies, set `ANTHROPIC_API_KEY` before starting.

## Test
    python -m pytest
