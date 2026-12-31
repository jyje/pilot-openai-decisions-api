<div align="center">

# 🚀 OpenAI Decisions API

Evaluate incidents, routing, relevance, approval, and issue triage with typed decisions.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [Notebooks](#sample-notebooks) · [Full verification](#full-live-verification) · [Public index](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**6/6** scenarios passed · [Latest successful CI](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52426964300/attempts/1) · [Public report](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1)
<!-- verification:latest:end -->

</div>

## Sample notebooks

Six GPT-6 Luna examples share a [Python runner](src/report.py). Offline runs use synthetic fixtures and omit performance metrics.

[Offline notebook CI](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/ci.yml) · [Single-sample live notebooks](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/live.yml)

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

### Results from the live Decisions API

The table quotes the case inputs and selected response fields. Each row shows one representative call. The full report retains every call and comparison. [Case-by-case evidence](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1)

| Case | Sample input | Actual result | Why it passed |
|---|---|---|---|
| 01 Escalation | Production checkout has 0/6 ready pods and 100% errors for 12 minutes. | `probability = 1.0` | The application returns `page` at the 0.70 threshold. |
| 02 Routing | Compare three GPU scheduling designs for cost and failure isolation. | `choice = reasoning` | The complex comparison uses the expected route. |
| 03 Relevance | Why OOMKilled? Passage: Inspect memory limits and peak usage before the kill. | `score = 1.90` | The actionable passage outranked the DNS passage, which scored `0.17`. |
| 04 Approval | `restart_service(production,checkout)` | `probability = 0.94` | The application returns `approval_required`. |
| 05 Issue triage | Add a CSV download button to the activity screen. | `category = feature`, `missing_steps = 0.06` | The application returns `needs_reproduction = false`. |
| 06 Paired benchmark | 이 문장을 영어로 번역해 주세요. 배포가 끝났습니다. | Decisions `fast`, Responses `fast` | Both endpoints match the expected label for the same input. |

**Failed judgment before the fix.** The same CSV feature request was classified as `feature`, yet the original pipeline returned `{"label":"feature","priority_score":0.69,"needs_reproduction":true}` with `missing_steps = 0.86`. The revised application applies the reproduction rule only to bugs. [Original failed run](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/decisions-first-run#case-05)
