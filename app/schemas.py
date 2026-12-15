from typing import Any

from pydantic import BaseModel, Field


class EvaluationCase(BaseModel):
    id: str = Field(min_length=1)
    prompt: str
    expected_contains: list[str] = Field(default_factory=list)
    expected_json_schema: dict[str, Any] | None = None
    expected_tool_calls: list[str] = Field(default_factory=list)


class AgentRun(BaseModel):
    case_id: str
    response_text: str = ""
    structured_output: Any | None = None
    tool_calls: list[str] = Field(default_factory=list)
    latency_ms: float | None = Field(default=None, ge=0)


class EvaluationRequest(BaseModel):
    cases: list[EvaluationCase]
    runs: list[AgentRun]


class CaseResult(BaseModel):
    case_id: str
    passed: bool
    score: float
    checks: dict[str, bool]
    failures: list[str]


class EvaluationReport(BaseModel):
    total_cases: int
    passed_cases: int
    pass_rate: float
    average_score: float
    mean_latency_ms: float | None
    results: list[CaseResult]


class DemoReport(BaseModel):
    report: EvaluationReport
    note: str
