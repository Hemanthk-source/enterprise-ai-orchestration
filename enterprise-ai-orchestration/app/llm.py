"""LLM connector: offline mock by default, Claude when ANTHROPIC_API_KEY is set."""
import os


class MockLLM:
    def complete(self, system: str, prompt: str) -> str:
        return f"[mock] {system} | Input: {prompt[:200]}"


class ClaudeLLM:
    def __init__(self):
        from anthropic import Anthropic
        self.client = Anthropic()  # reads ANTHROPIC_API_KEY
        self.model = os.getenv("LLM_MODEL", "claude-sonnet-5-5")

    def complete(self, system: str, prompt: str) -> str:
        reply = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(b.text for b in reply.content if b.type == "text")


def get_llm():
    return ClaudeLLM() if os.getenv("ANTHROPIC_API_KEY") else MockLLM()
