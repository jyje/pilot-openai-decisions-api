"""RAG reranking. Synthetic examples and offline answers."""

QUESTIONS = [
    {
        "instructions": "Rate how directly the passage answers the question.",
        "levels": [
            {"description": "Unrelated", "label": "irrelevant"},
            {"description": "Relevant context without an actionable answer", "label": "partial"},
            {"description": "Directly answers with a concrete check", "label": "direct"},
        ],
        "name": "relevance",
        "type": "score",
    }
]
EXAMPLES = [
    (
        "Why OOMKilled? Passage: DNS records identify services.",
        [{"name": "relevance", "score": 0.02, "type": "score"}],
    ),
    (
        "Why OOMKilled? Passage: Inspect memory limits and peak usage before the kill.",
        [{"name": "relevance", "score": 1.95, "type": "score"}],
    ),
    (
        "Why OOMKilled? Passage: Pods have resource limits.",
        [{"name": "relevance", "score": 0.88, "type": "score"}],
    ),
]
