# 🚀 OpenAI Decisions API

[English](README.md) · [한국어](README-ko.md) · [CI](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/ci.yml) · [Live notebooks](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/live.yml)

Six GPT-6 Luna examples share a [Python runner](src/report.py). Offline runs use synthetic fixtures and omit performance metrics.

| ID | Notebook | Inputs | Live calls |
|---|---|---|---|
| 01 | [Kubernetes incident escalation](src/notebooks/01-incident.ipynb) | [Python](src/case01_incident/sample.py) | 3 |
| 02 | [LLM routing](src/notebooks/02-routing.ipynb) | [Python](src/case02_routing/sample.py) | 3 |
| 03 | [RAG reranking](src/notebooks/03-relevance.ipynb) | [Python](src/case03_relevance/sample.py) | 3 |
| 04 | [MCP approval review](src/notebooks/04-approval.ipynb) | [Python](src/case04_approval/sample.py) | 3 |
| 05 | [Issue triage](src/notebooks/05-issues.ipynb) | [Python](src/case05_issues/sample.py) | 3 |
| 06 | [Paired endpoint benchmark](src/notebooks/06-benchmark.ipynb) | [Python](src/case06_benchmark/sample.py) | 12 |

```sh
cd src
uv sync --extra notebook
uv run pytest -q
uv run python main.py 1 --threshold 0.6
uv run --extra notebook jupyter lab notebooks
```

Set OPENAI_API_KEY and run `uv run python main.py 6 --live` for the paid comparison. In Actions, replace the placeholder secret and select main, sample and live. Preview is free. Use public inputs only. Artifacts expire after 14 days. Publish optionally writes a public results branch.

Case 06 alternates call order on six labeled inputs. Responses must return one label. Refusals and invalid labels count as misses. Median latency includes network time. This small comparison cannot establish general performance. No infrastructure actions or MCP calls are executed.

[Decisions API](https://developers.openai.com/api/docs/guides/decisions) · [Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · USD / 1M tokens, short context, estimated only. Input $0.10, cached $0.01, 30m write $0.125, output $0 Decisions / $0.50 Responses.

## Full live verification

[GitHub Actions](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/live-verification.yml) runs all 6 cases against the live OpenAI API. Each run summary links to a permanent public report with the complete input, observed response, reasoning-summary availability, and acceptance criteria.

The earlier run covered [case 06 preview](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52421436141). The full workflow repeats every case with the same evidence format. [Verification method](https://github.com/jyje/pilot-openai-llm/tree/main/verification)
