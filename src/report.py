"""Decision samples and a paired comparison on identical labeled examples."""

import argparse
import json
import os
from importlib import import_module
from statistics import median
from time import perf_counter

MODEL = "gpt-6-luna"
CASES = ["incident", "routing", "relevance", "approval", "issues", "benchmark"]


def sample(case):
    return import_module(f"case{case:02}_{CASES[case - 1]}.sample")


def metrics(endpoint, usage, elapsed):
    details = usage.get("input_tokens_details") or {}
    total = usage["input_tokens"]
    read = details.get("cached_tokens") or 0
    write = details.get("cache_write_tokens") or 0
    output = usage.get("output_tokens") or 0
    # Short context, default 30-minute cache writes. Decisions has free output.
    price = (total - read - write) * 0.10 + read * 0.01 + write * 0.125
    if endpoint == "responses":
        price += output * 0.50
    return {
        "latency_ms": round(elapsed * 1000, 2),
        "input_tokens": total,
        "output_tokens": output,
        "cache_read": read,
        "cache_write": write,
        "estimated_usd": round(price / 1e6, 10),
    }


def request(client, endpoint, text, questions):
    if endpoint == "decisions":
        start = perf_counter()
        result = client.decisions.create(model=MODEL, input=text, questions=questions)
        elapsed = perf_counter() - start
        answers = [a.model_dump(exclude_none=True) for a in result.answers]
    else:
        q = questions[0]
        labels = [c["value"] for c in q["choices"]]
        instructions = (
            q["instructions"] + "\n" + json.dumps(q["choices"]) + "\nReturn one label only."
        )
        start = perf_counter()
        result = client.responses.create(
            model=MODEL,
            input=text,
            instructions=instructions,
            store=False,
            reasoning={"effort": "none"},
            max_output_tokens=64,
        )
        elapsed = perf_counter() - start
        label = result.output_text.strip()
        answers = [
            {
                "type": "choice",
                "name": q["name"],
                "choice": label if label in labels else None,
                "raw": label,
            }
        ]
    return answers, metrics(endpoint, result.usage.model_dump(), elapsed)


def interpret(case, answers, threshold):
    by_name = {a["name"]: a for a in answers if a["type"] != "refusal"}
    if not {q["name"] for q in sample(case).QUESTIONS} <= by_name.keys():
        return "manual_review"
    if case in (1, 4):
        p = by_name["flag"]["probability"]
        if not 0 <= p <= 1:
            return "manual_review"
        if case == 4:
            return "approval_required" if p >= threshold else "check_policy"
        return "page" if p >= threshold else "monitor"
    if case in (2, 6):
        return by_name["route"]["choice"]
    if case == 3:
        return round(by_name["relevance"]["score"], 4)
    category = by_name["category"]["choice"]
    return {
        "label": category,
        "priority_score": by_name["severity"]["score"],
        "needs_reproduction": category == "bug"
        and by_name["missing_steps"]["probability"] >= threshold,
    }


def run(case, live=False, threshold=0.7, client=None):
    if not 0 <= threshold <= 1:
        raise ValueError("Threshold must be in [0, 1]")
    data = sample(case)
    if live and client is None:
        key = os.getenv("OPENAI_API_KEY", "").strip()
        if not key or key == "DUMMY_REPLACE_ME":
            raise ValueError("Replace the placeholder OPENAI_API_KEY")
        from openai import OpenAI

        client = OpenAI(max_retries=0, timeout=45)
    rows = []
    for i, (text, fixture) in enumerate(data.EXAMPLES):
        endpoints = ["decisions", "responses"] if case == 6 else ["decisions"]
        if i % 2:
            endpoints.reverse()
        for endpoint in endpoints:
            if live:
                answers, stats = request(client, endpoint, text, data.QUESTIONS)
            else:
                answers, stats = fixture, {}
            value = interpret(case, answers, threshold)
            row = {
                "input": text,
                "endpoint": endpoint,
                "answers": answers,
                "decision": value,
                **stats,
            }
            if case == 6:
                row["expected"] = data.LABELS[i]
                if live:
                    row["correct"] = value == row["expected"]
            rows.append(row)
    if case == 3:
        rows.sort(
            key=lambda r: r["decision"] if isinstance(r["decision"], (float, int)) else -1,
            reverse=True,
        )
    summary = {}
    if live:
        for name in sorted({r["endpoint"] for r in rows}):
            group = [r for r in rows if r["endpoint"] == name]
            summary[name] = {
                "requests": len(group),
                "median_ms": median(r["latency_ms"] for r in group),
                "estimated_usd": round(sum(r["estimated_usd"] for r in group), 10),
            }
            if case == 6:
                summary[name]["accuracy"] = sum(r["correct"] for r in group) / len(group)
    return {"mode": "live" if live else "offline", "model": MODEL, "rows": rows, "summary": summary}


def cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", type=int, choices=range(1, 7), nargs="?", default=1)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--threshold", type=float, default=0.7)
    args = parser.parse_args()
    print(json.dumps(run(args.case, args.live, args.threshold), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    cli()
