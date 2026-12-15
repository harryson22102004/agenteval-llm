import json
import re
from typing import Protocol

from app.schemas import AgentRun


class Agent(Protocol):
    def run(self, case_id: str, prompt: str) -> AgentRun:
        """Execute one case and return a normalized result."""


class DemoAgent:
    """Offline deterministic fixture; marked tool calls are recorded, not executed."""

    tool_pattern = re.compile(r"\[\[tool:([a-zA-Z0-9_.-]+)\]\]")

    def run(self, case_id: str, prompt: str) -> AgentRun:
        payload = {"status": "ok", "count": 2, "message": "READY"}
        calls = self.tool_pattern.findall(prompt)
        return AgentRun(
            case_id=case_id,
            response_text="READY " + json.dumps(payload, sort_keys=True),
            structured_output=payload,
            tool_calls=calls,
            latency_ms=1.0,
        )
