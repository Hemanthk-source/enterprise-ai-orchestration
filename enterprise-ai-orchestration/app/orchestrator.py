"""Routes a request to agents, runs them with retries, and keeps an audit log."""
import re
import time
import uuid
from datetime import datetime, timezone

from .agents import AGENTS


class Orchestrator:
    def __init__(self, llm, retries: int = 2, delay: float = 1.0):
        self.llm, self.retries, self.delay = llm, retries, delay
        self.audit_log: list[dict] = []  # in memory; use a database in production

    def route(self, task: str) -> list[str]:
        words = set(re.findall(r"[a-z]+", task.lower()))
        matches = [n for n, a in AGENTS.items() if words & set(a.keywords)]
        return matches or ["general"]

    def _run_agent(self, name: str, task: str) -> dict:
        error = ""
        for attempt in range(self.retries + 1):
            try:
                output = AGENTS[name].run(self.llm, task)
                return {"agent": name, "status": "ok", "output": output}
            except Exception as exc:
                error = str(exc)
                if attempt < self.retries:
                    time.sleep(self.delay)
        return {"agent": name, "status": "failed", "output": error}

    def handle(self, task: str, user: str = "anonymous") -> dict:
        record = {
            "id": str(uuid.uuid4()),
            "time": datetime.now(timezone.utc).isoformat(),
            "user": user,
            "task": task,
            "results": [self._run_agent(n, task) for n in self.route(task)],
        }
        self.audit_log.append(record)
        return record
