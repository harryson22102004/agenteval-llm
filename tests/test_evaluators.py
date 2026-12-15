from app.evaluators import evaluate_case
from app.providers import DemoAgent
from app.schemas import EvaluationCase


def test_demo_agent_passes_checks():
    case = EvaluationCase(
        id="case-1",
        prompt="[[tool:jobs.search]] return READY",
        expected_contains=["READY"],
        expected_json_schema={
            "type": "object",
            "required": ["status", "count"],
            "properties": {"status": {"type": "string"}, "count": {"type": "integer"}},
        },
        expected_tool_calls=["jobs.search"],
    )
    result = evaluate_case(case, DemoAgent().run(case.id, case.prompt))
    assert result.passed
    assert result.score == 1.0


def test_missing_run_fails():
    case = EvaluationCase(id="missing", prompt="do work", expected_contains=["done"])
    result = evaluate_case(case, None)
    assert not result.passed
    assert result.checks["response_present"] is False
