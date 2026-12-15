import json
from pathlib import Path

from app.engine import evaluate_suite
from app.providers import DemoAgent
from app.schemas import EvaluationCase


def main() -> None:
    source = Path(__file__).resolve().parents[1] / "examples" / "sample_cases.json"
    cases = [EvaluationCase.model_validate(item) for item in json.loads(source.read_text(encoding="utf-8"))]
    agent = DemoAgent()
    runs = [agent.run(case.id, case.prompt) for case in cases]
    report = evaluate_suite(cases, runs)
    print(report.model_dump_json(indent=2))
    if report.passed_cases != report.total_cases:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
