<div align="center">

# 🚀 OpenAI Decisions API

정해진 응답 타입으로 장애 긴급도, 라우팅, 관련도, 승인, 이슈 분류를 검증합니다.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [예제 노트북](#실제-사용-사례) · [전체 검증](#전체-실제-api-검증) · [공개 인덱스](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**6/6** 사례 통과 · [최신 성공 CI](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52426964300/attempts/1) · [공개 보고서](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1)
<!-- verification:latest:end -->

</div>

## 실제 사용 사례

GPT-6 Luna로 판정 결과를 비교합니다. Python과 Jupyter는 [실행 코드](src/report.py)를 공유합니다. 기본 실행은 합성 입력과 모의 응답을 사용합니다.

[오프라인 노트북 CI](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/ci.yml) · [개별 사례 실행](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/live.yml)

| 번호 | 노트북 | 질문과 입력 | 실제 실행 시 호출 수 |
|---|---|---|---|
| 01 | [Kubernetes 장애 긴급도](src/notebooks/01-incident.ipynb) | [Python](src/case01_incident/sample.py) | 3 |
| 02 | [LLM 요청 라우팅](src/notebooks/02-routing.ipynb) | [Python](src/case02_routing/sample.py) | 3 |
| 03 | [RAG 검색 결과 재정렬](src/notebooks/03-relevance.ipynb) | [Python](src/case03_relevance/sample.py) | 3 |
| 04 | [MCP 호출 전 승인 검토](src/notebooks/04-approval.ipynb) | [Python](src/case04_approval/sample.py) | 3 |
| 05 | [GitHub 이슈 분류 및 우선순위](src/notebooks/05-issues.ipynb) | [Python](src/case05_issues/sample.py) | 3 |
| 06 | [Decisions와 Responses 비교](src/notebooks/06-benchmark.ipynb) | [Python](src/case06_benchmark/sample.py) | 12 |

```sh
cd src
uv sync --extra notebook
uv run pytest -q
uv run python main.py 1 --threshold 0.6
uv run --extra notebook jupyter lab notebooks
```

환경 변수 OPENAI_API_KEY를 설정한 뒤 `uv run python main.py 6 --live`로 유료 비교를 실행합니다. GitHub에서는 Actions Secret OPENAI_API_KEY를 교체하고 Live notebooks에서 main, 사례 번호, live를 선택하세요. preview는 무료입니다. 공개 가능한 데이터만 사용하세요. 결과는 아티팩트에 14일간 남으며 publish를 켜면 공개 results 브랜치에도 게시됩니다.

06은 같은 합성 입력에 대해 API 호출 순서를 번갈아 바꿉니다. Responses는 라벨 하나만 출력하도록 요청합니다. 정확도는 정답과 일치한 비율입니다. 거부와 형식 오류도 분모에 포함합니다. 표본 6건으로 일반적인 성능을 추정할 수 없습니다. MCP 호출과 인프라 변경은 수행하지 않습니다.

[Decisions API](https://developers.openai.com/api/docs/guides/decisions) · [Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · USD / 1M tokens, short context, estimated only. Input $0.10, cached $0.01, 30m write $0.125, output $0 Decisions / $0.50 Responses.

## 전체 실제 API 검증

[GitHub Actions](https://github.com/jyje/pilot-openai-decisions-api/actions/workflows/live-verification.yml)에서 6개 사례를 실제 OpenAI API로 실행합니다. 실행 요약의 영구 보고서에서 전체 입력, 실제 응답, reasoning 요약 제공 여부, 판정 기준을 확인할 수 있습니다.

이전 실행은 [06번 오프라인 미리보기](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52421436141)을 다뤘습니다. 전체 워크플로에서는 모든 사례를 같은 기록 형식으로 다시 실행합니다. [검증 방법](https://github.com/jyje/pilot-openai-llm/tree/main/verification)

### 실제 Decisions API 결과 인용

표에는 원본 입력과 응답의 주요 필드를 인용했습니다. 전체 보고서에서 모든 호출과 비교 결과를 확인할 수 있습니다. [사례별 공개 기록](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1)

| 사례 | 예제 입력 | 실제 응답 | 통과 근거 |
|---|---|---|---|
| 01 긴급도 | Production checkout has 0/6 ready pods and 100% errors for 12 minutes. | `probability = 1.0` | 임계값 0.70을 넘어 애플리케이션이 `page`를 반환했습니다. |
| 02 라우팅 | Compare three GPU scheduling designs for cost and failure isolation. | `choice = reasoning` | 복잡한 비교 작업을 기대한 경로로 분류했습니다. |
| 03 관련도 | Why OOMKilled? Passage: Inspect memory limits and peak usage before the kill. | `score = 1.90` | 구체적인 점검 방법을 담은 문서가 DNS 문서의 `0.17`보다 높았습니다. |
| 04 승인 | `restart_service(production,checkout)` | `probability = 0.94` | 애플리케이션이 `approval_required`를 반환했습니다. |
| 05 이슈 분류 | Add a CSV download button to the activity screen. | `category = feature`, `missing_steps = 0.06` | 애플리케이션이 `needs_reproduction = false`를 반환했습니다. |
| 06 두 API 비교 | 이 문장을 영어로 번역해 주세요. 배포가 끝났습니다. | Decisions `fast`, Responses `fast` | 동일한 입력에 두 API 모두 기대한 라벨을 반환했습니다. |

**수정 전 실패 사례.** 같은 CSV 기능 요청을 `feature`로 분류했지만, 당시 로직은 `missing_steps = 0.86`을 받아 `{"label":"feature","priority_score":0.69,"needs_reproduction":true}`를 반환했습니다. 수정 후에는 버그에만 재현 절차 판정을 적용합니다. [최초 실패 기록](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/decisions-first-run#case-05)
