"""Specialist agents. Add a new one by adding an entry to AGENTS."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Agent:
    name: str
    instructions: str
    keywords: tuple[str, ...]

    def run(self, llm, task: str) -> str:
        return llm.complete(self.instructions, task)


AGENTS = {
    a.name: a
    for a in (
        Agent("hr", "You are an HR assistant.",
              ("leave", "holiday", "payroll", "hiring", "employee")),
        Agent("finance", "You are a finance analyst.",
              ("invoice", "budget", "expense", "revenue", "payment")),
        Agent("it", "You are an IT support engineer.",
              ("password", "laptop", "server", "vpn", "access")),
        Agent("general", "You are a helpful enterprise assistant.", ()),
    )
}
