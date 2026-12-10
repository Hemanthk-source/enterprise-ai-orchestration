from app.llm import MockLLM
from app.orchestrator import Orchestrator


def test_routes_to_multiple_agents():
    o = Orchestrator(MockLLM())
    assert o.route("Reset my password and check my leave") == ["hr", "it"]


def test_fallback_and_audit():
    o = Orchestrator(MockLLM())
    result = o.handle("Hello there")
    assert result["results"][0]["agent"] == "general"
    assert len(o.audit_log) == 1


def test_failure_is_reported():
    class Broken:
        def complete(self, *_):
            raise RuntimeError("down")

    o = Orchestrator(Broken(), delay=0)
    assert o.handle("invoice")["results"][0]["status"] == "failed"
