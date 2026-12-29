"""Issue triage. Synthetic examples and offline answers."""

QUESTIONS = [
    {
        "choices": [
            {"description": "Unexpected behavior", "value": "bug"},
            {"description": "New capability", "value": "feature"},
            {"description": "Documentation change", "value": "docs"},
        ],
        "instructions": "Classify the issue.",
        "name": "category",
        "type": "choice",
    },
    {
        "instructions": "Rate user impact.",
        "levels": [
            {"description": "No loss of function", "label": "low"},
            {"description": "Workaround exists", "label": "medium"},
            {"description": "Critical path blocked without workaround", "label": "high"},
        ],
        "name": "severity",
        "type": "score",
    },
    {
        "instructions": "Are reproduction steps missing for a reported bug? Answer false "
        "for feature requests and documentation changes.",
        "name": "missing_steps",
        "type": "predicate",
    },
]
EXAMPLES = [
    (
        "Production sign-in is completely broken for all users. No workaround.",
        [
            {"choice": "bug", "name": "category", "type": "choice"},
            {"name": "severity", "score": 1.98, "type": "score"},
            {"name": "missing_steps", "probability": 0.95, "type": "predicate"},
        ],
    ),
    (
        "Add a CSV download button to the activity screen.",
        [
            {"choice": "feature", "name": "category", "type": "choice"},
            {"name": "severity", "score": 0.12, "type": "score"},
            {"name": "missing_steps", "probability": 0.03, "type": "predicate"},
        ],
    ),
    (
        "Correct the installation command in README.",
        [
            {"choice": "docs", "name": "category", "type": "choice"},
            {"name": "severity", "score": 0.05, "type": "score"},
            {"name": "missing_steps", "probability": 0.01, "type": "predicate"},
        ],
    ),
]
