from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_demo():
    assert client.get("/health").json()["status"] == "ok"
    response = client.post("/evaluate/demo")
    assert response.status_code == 200
    report = response.json()["report"]
    assert report["total_cases"] == 2
    assert report["passed_cases"] == 2


def test_manual_evaluation():
    payload = {
        "cases": [{"id": "case-x", "prompt": "respond", "expected_contains": ["hello"]}],
        "runs": [{"case_id": "case-x", "response_text": "hello there"}],
    }
    response = client.post("/evaluate", json=payload)
    assert response.status_code == 200
    assert response.json()["pass_rate"] == 1.0
