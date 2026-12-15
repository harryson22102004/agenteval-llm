from collections.abc import Sequence

from app.evaluators import evaluate_case
from app.schemas import AgentRun, EvaluationCase, EvaluationReport


def evaluate_suite(cases: Sequence[EvaluationCase], runs: Sequence[AgentRun]) -> EvaluationReport:
    by_case_id = {run.case_id: run for run in runs}
    results = [evaluate_case(case, by_case_id.get(case.id)) for case in cases]
    total = len(cases)
    passed = sum(result.passed for result in results)
    latencies = [run.latency_ms for run in runs if run.latency_ms is not None]

    return EvaluationReport(
        total_cases=total,
        passed_cases=passed,
        pass_rate=round(passed / total, 4) if total else 0.0,
        average_score=round(sum(result.score for result in results) / total, 4) if total else 0.0,
        mean_latency_ms=round(sum(latencies) / len(latencies), 2) if latencies else None,
        results=results,
    )
