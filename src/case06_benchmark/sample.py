"""Paired endpoint benchmark. Synthetic examples and offline answers."""

QUESTIONS = [
    {
        "choices": [
            {"description": "Simple transformation or extraction", "value": "fast"},
            {"description": "Complex multi-step analysis or design", "value": "reasoning"},
            {"description": "Requires current internal documents or facts", "value": "retrieval"},
        ],
        "instructions": "Choose the workload route based on the request.",
        "name": "route",
        "type": "choice",
    }
]
EXAMPLES = [
    (
        "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
        [{"choice": "fast", "name": "route", "type": "choice"}],
    ),
    (
        "Compare three GPU scheduling designs for cost and failure isolation.",
        [{"choice": "reasoning", "name": "route", "type": "choice"}],
    ),
    (
        "사내 최신 서비스별 온콜 담당자가 누구인가요?",
        [{"choice": "retrieval", "name": "route", "type": "choice"}],
    ),
    (
        "Look up our current travel policy.",
        [{"choice": "retrieval", "name": "route", "type": "choice"}],
    ),
    (
        "Extract the namespace from namespace=demo.",
        [{"choice": "fast", "name": "route", "type": "choice"}],
    ),
    (
        "이중 리전 장애를 고려한 일관성 보장 알고리즘을 설계해 줘.",
        [{"choice": "reasoning", "name": "route", "type": "choice"}],
    ),
]
LABELS = ["fast", "reasoning", "retrieval", "retrieval", "fast", "reasoning"]
