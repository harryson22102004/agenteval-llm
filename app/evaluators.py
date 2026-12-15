from jsonschema import ValidationError, validate

from app.schemas import AgentRun, CaseResult, EvaluationCase


def evaluate_case(case: EvaluationCase, run: AgentRun | None) -> CaseResult:
    checks: dict[str, bool] = {}
    failures: list[str] = []
    response = run.response_text if run else ""

    checks["response_present"] = bool(response.strip())
    if not checks["response_present"]:
        failures.append("Agent response is missing or empty.")

    if case.expected_contains:
        checks["required_phrases"] = all(
            phrase.casefold() in response.casefold() for phrase in case.expected_contains
        )
        if not checks["required_phrases"]:
            failures.append("One or more required phrases were not found.")

    if case.expected_json_schema is not None:
        valid = False
        if run is not None and run.structured_output is not None:
            try:
                validate(instance=run.structured_output, schema=case.expected_json_schema)
                valid = True
            except (ValidationError, TypeError):
                valid = False
        checks["json_schema"] = valid
        if not valid:
            failures.append("Structured output is missing or does not satisfy its JSON Schema.")

    if case.expected_tool_calls:
        observed = set(run.tool_calls if run else [])
        checks["expected_tool_calls"] = set(case.expected_tool_calls).issubset(observed)
        if not checks["expected_tool_calls"]:
            failures.append("Expected tool-call names are missing from the run log.")

    score = sum(checks.values()) / len(checks) if checks else 0.0
    return CaseResult(
        case_id=case.id,
        passed=bool(checks) and all(checks.values()),
        score=round(score, 4),
        checks=checks,
        failures=failures,
    )
