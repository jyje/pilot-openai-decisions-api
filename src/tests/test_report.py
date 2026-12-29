from unittest.mock import Mock

import pytest
from openai import OpenAI

import report


def test_sdk():
    with OpenAI(api_key="offline") as client:
        assert callable(client.decisions.create)


def test_placeholder(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "DUMMY_REPLACE_ME")
    with pytest.raises(ValueError, match="placeholder"):
        report.run(6, live=True)


def test_threshold_and_review():
    assert report.run(1, threshold=0.6)["rows"][2]["decision"] == "page"
    assert report.run(1)["rows"][2]["decision"] == "monitor"
    assert report.run(4)["rows"][0]["decision"] == "check_policy"
    assert report.interpret(4, [{"type": "refusal", "name": "flag"}], 0.7) == "manual_review"


def test_ranking_and_multi():
    assert [r["decision"] for r in report.run(3)["rows"]] == [1.95, 0.88, 0.02]
    row = report.run(5)["rows"][0]
    assert len(row["answers"]) == 3
    assert row["decision"]["needs_reproduction"]


def test_reproduction_only_applies_to_bugs():
    for category in ("feature", "docs"):
        answers = [
            {"type": "choice", "name": "category", "choice": category},
            {"type": "score", "name": "severity", "score": 0.4},
            {"type": "predicate", "name": "missing_steps", "probability": 0.99},
        ]
        assert report.interpret(5, answers, 0.7)["needs_reproduction"] is False


def test_rates():
    usage = {
        "input_tokens": 1000,
        "input_tokens_details": {"cached_tokens": 200, "cache_write_tokens": 100},
        "output_tokens": 10,
    }
    assert report.metrics("decisions", usage, 1)["estimated_usd"] == pytest.approx(0.0000845)
    assert report.metrics("responses", usage, 1)["estimated_usd"] == pytest.approx(0.0000895)


def test_paired_calls():
    client = Mock()
    response = client.responses.create.return_value
    response.output_text = "invalid"
    decision = client.decisions.create.return_value
    item = Mock()
    item.model_dump.return_value = {"name": "route", "choice": "fast", "type": "choice"}
    decision.answers = [item]
    for r in [decision, response]:
        r.usage.model_dump.return_value = {"input_tokens": 100}
    result = report.run(6, live=True, client=client)
    assert len(result["rows"]) == 12
    assert result["summary"]["decisions"]["accuracy"] == pytest.approx(2 / 6)
    assert result["summary"]["responses"]["accuracy"] == 0
    assert [r["endpoint"] for r in result["rows"][:4]] == [
        "decisions",
        "responses",
        "responses",
        "decisions",
    ]
    assert [c.kwargs["input"] for c in client.decisions.create.call_args_list] == [
        c.kwargs["input"] for c in client.responses.create.call_args_list
    ]
