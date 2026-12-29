"""Kubernetes incident escalation. Synthetic examples and offline answers."""

QUESTIONS = [
    {
        "instructions": "Does this incident require immediate on-call intervention "
        "due to sustained production impact?",
        "name": "flag",
        "type": "predicate",
    }
]
EXAMPLES = [
    (
        "Production checkout has 0/6 ready pods and 100% errors for 12 minutes.",
        [{"name": "flag", "probability": 0.99, "type": "predicate"}],
    ),
    (
        "Dev pod restarted during a planned rollout. All checks pass.",
        [{"name": "flag", "probability": 0.04, "type": "predicate"}],
    ),
    (
        "Intermittent production timeouts for one tenant. Impact unknown.",
        [{"name": "flag", "probability": 0.63, "type": "predicate"}],
    ),
]
