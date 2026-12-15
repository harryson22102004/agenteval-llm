import json
from pathlib import Path

from fastapi import FastAPI

from app.engine import evaluate_suite
from app.providers import DemoAgent
from app.schemas import DemoReport, EvaluationCase, EvaluationReport, EvaluationRequest

app = FastAPI(
    title="AgentEval LLM",
    description="Evaluate LLM-agent responses, structured outputs and recorded tool calls.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "agenteval-llm"}


@app.post("/evaluate", response_model=EvaluationReport)
def evaluate(payload: EvaluationRequest) -> EvaluationReport:
    return evaluate_suite(payload.cases, payload.runs)


@app.post("/evaluate/demo", response_model=DemoReport)
def evaluate_demo() -> DemoReport:
    path = Path(__file__).resolve().parents[1] / "examples" / "sample_cases.json"
    raw_cases = json.loads(path.read_text(encoding="utf-8"))
    cases = [EvaluationCase.model_validate(item) for item in raw_cases]
    agent = DemoAgent()
    runs = [agent.run(case.id, case.prompt) for case in cases]
    return DemoReport(
        report=evaluate_suite(cases, runs),
        note="Offline deterministic fixture only; tool-call markers are logged and not executed.",
    )
