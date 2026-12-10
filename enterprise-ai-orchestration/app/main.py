"""REST API."""
import os
import secrets

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from .agents import AGENTS
from .llm import get_llm
from .orchestrator import Orchestrator

app = FastAPI(title="Enterprise AI Orchestration")
orchestrator = Orchestrator(get_llm())


def check_key(x_api_key: str = Header("")):
    expected = os.getenv("APP_API_KEY", "dev-key")  # change outside local use
    if not secrets.compare_digest(x_api_key.encode(), expected.encode()):
        raise HTTPException(401, "Invalid API key")


class TaskRequest(BaseModel):
    task: str = Field(min_length=1, max_length=4000)
    user: str = "anonymous"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/agents", dependencies=[Depends(check_key)])
def agents():
    return list(AGENTS)


@app.post("/tasks", dependencies=[Depends(check_key)])
def create_task(req: TaskRequest):
    return orchestrator.handle(req.task, req.user)


@app.get("/audit", dependencies=[Depends(check_key)])
def audit():
    return orchestrator.audit_log
