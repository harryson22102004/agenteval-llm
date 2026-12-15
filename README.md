# AgentEval LLM

A provider-agnostic evaluation framework for LLM-agent outputs. Submit evaluation cases and recorded agent runs, then validate response content, JSON Schema constraints, and expected tool-call names.

## Implemented

- Evaluation case and agent-run data models.
- Non-empty response and required-phrase checks.
- JSON Schema validation for structured outputs.
- Expected tool-call-name checks against recorded run logs.
- Per-case scores and suite pass rate, average score, and mean latency.
- FastAPI endpoints, deterministic offline demo, tests, and Docker configuration.

**Scope note:** the included demo is a local fixture, not a live LLM and not an external tool executor. Tool-call validation checks recorded tool names; it does not prove that an external side effect occurred. Semantic grading, hallucination detection, and model-provider integrations are future extensions.

## Quick start

Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

Run the deterministic demonstration:

```bash
python -m scripts.run_demo
```

Run tests:

```bash
pytest -q
```

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/evaluate` | Evaluate supplied cases against recorded runs |
| POST | `/evaluate/demo` | Run the offline example suite |

## Evaluation checks

- Response present.
- Required phrases (case-insensitive).
- Structured output valid against JSON Schema.
- Expected tool-call names present in the run log.

Each case score is the fraction of applicable checks that pass. The suite reports pass rate, average case score, and mean supplied latency. Treat these as diagnostics, not a universal measure of answer quality.

## Add a real model adapter

Implement the `Agent` protocol in `app/providers.py`. Return a normalized `AgentRun` with response text, parsed structured output, tool-call names and measured latency. Keep API credentials in environment variables and never commit secrets.

## Architecture

```text
Cases + recorded runs -> evaluation engine
                           |       |       |
                       text checks schema tool-log checks
                           \       |       /
                             case scores
                                  |
                             suite report
                                  |
                                FastAPI
```

## License

MIT
