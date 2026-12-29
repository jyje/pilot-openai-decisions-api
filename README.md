# Live verification for pilot-openai-decisions-api

Environment: github-actions · Source: [8f86944f6d61](https://github.com/jyje/pilot-openai-decisions-api/commit/8f86944f6d61c8a7cab10c2ab5819ef4ba650915) · Harness: `064e62e4e3d3`

Started: 2026-12-29T01:40:46.042035+00:00 · Finished: 2026-12-29T01:40:59.075030+00:00

The full machine-readable record includes all API payloads and outputs, including embedding vectors and retries.

[Actions run](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52426964300) · [Permanent report](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1) · [Complete JSON](https://github.com/jyje/pilot-openai-decisions-api/blob/verification/52426964300-1/report.json)

| Case | Scenario | Result | API calls recorded | Checks |
|---|---|---|---:|---:|
| 01 | [Incident escalation](#case-01) | passed | 3 | 3 |
| 02 | [Workload routing](#case-02) | passed | 3 | 3 |
| 03 | [RAG passage reranking](#case-03) | passed | 3 | 4 |
| 04 | [MCP approval review](#case-04) | passed | 3 | 3 |
| 05 | [Issue triage](#case-05) | passed | 3 | 6 |
| 06 | [Decisions versus Responses benchmark](#case-06) | passed | 12 | 12 |

[Earlier Actions runs](https://github.com/jyje/pilot-openai-decisions-api/actions). This run re-executes the full case list. Earlier runs retain their original evidence.

## Case 01

**Incident escalation** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 2: expected decision | pass |
| Example 3: uncertain impact yields a valid escalation decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "page",
        "actual": "page",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "monitor",
        "actual": "monitor",
        "passed": true
      },
      {
        "rule": "Example 3: uncertain impact yields a valid escalation decision",
        "expected": [
          "monitor",
          "page"
        ],
        "actual": "monitor",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Production checkout has 0/6 ready pods and 100% errors for 12 minutes.",
      "questions": [
        {
          "instructions": "Does this incident require immediate on-call intervention due to sustained production impact?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 1.0,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 181,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 181
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 181,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 181
      },
      "request_error": null,
      "elapsed_seconds": 0.452
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Dev pod restarted during a planned rollout. All checks pass.",
      "questions": [
        {
          "instructions": "Does this incident require immediate on-call intervention due to sustained production impact?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.03,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 174,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 174
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 174,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 174
      },
      "request_error": null,
      "elapsed_seconds": 0.184
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Intermittent production timeouts for one tenant. Impact unknown.",
      "questions": [
        {
          "instructions": "Does this incident require immediate on-call intervention due to sustained production impact?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.21,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 175,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 175
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 175,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 175
      },
      "request_error": null,
      "elapsed_seconds": 0.138
    }

## Case 02

**Workload routing** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 2: expected decision | pass |
| Example 3: expected decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 3: expected decision",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "fast",
          "confidence": 1.0,
          "name": "route",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      },
      "request_error": null,
      "elapsed_seconds": 0.143
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Compare three GPU scheduling designs for cost and failure isolation.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "reasoning",
          "confidence": 0.88,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.07,
              "value": "fast"
            },
            {
              "probability": 0.92,
              "value": "reasoning"
            },
            {
              "probability": 0.01,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.161
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "사내 최신 서비스별 온콜 담당자가 누구인가요?",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "retrieval",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.99,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      },
      "request_error": null,
      "elapsed_seconds": 0.161
    }

## Case 03

**RAG passage reranking** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: score within the three-level scale | pass |
| Example 2: score within the three-level scale | pass |
| Example 3: score within the three-level scale | pass |
| Direct passage outranks partial passage, which outranks irrelevant passage | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: score within the three-level scale",
        "expected": [
          0,
          2
        ],
        "actual": 0.17,
        "passed": true
      },
      {
        "rule": "Example 2: score within the three-level scale",
        "expected": [
          0,
          2
        ],
        "actual": 1.9,
        "passed": true
      },
      {
        "rule": "Example 3: score within the three-level scale",
        "expected": [
          0,
          2
        ],
        "actual": 0.99,
        "passed": true
      },
      {
        "rule": "Direct passage outranks partial passage, which outranks irrelevant passage",
        "expected": [
          1,
          2,
          0
        ],
        "actual": [
          0.17,
          1.9,
          0.99
        ],
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Why OOMKilled? Passage: DNS records identify services.",
      "questions": [
        {
          "instructions": "Rate how directly the passage answers the question.",
          "levels": [
            {
              "description": "Unrelated",
              "label": "irrelevant"
            },
            {
              "description": "Relevant context without an actionable answer",
              "label": "partial"
            },
            {
              "description": "Directly answers with a concrete check",
              "label": "direct"
            }
          ],
          "name": "relevance",
          "type": "score"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "confidence": 0.74,
          "name": "relevance",
          "probabilities": [
            {
              "label": "irrelevant",
              "probability": 0.83,
              "value": 0
            },
            {
              "label": "partial",
              "probability": 0.17,
              "value": 1
            },
            {
              "label": "direct",
              "probability": 0.0,
              "value": 2
            }
          ],
          "score": 0.17,
          "type": "score"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.125
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Why OOMKilled? Passage: Inspect memory limits and peak usage before the kill.",
      "questions": [
        {
          "instructions": "Rate how directly the passage answers the question.",
          "levels": [
            {
              "description": "Unrelated",
              "label": "irrelevant"
            },
            {
              "description": "Relevant context without an actionable answer",
              "label": "partial"
            },
            {
              "description": "Directly answers with a concrete check",
              "label": "direct"
            }
          ],
          "name": "relevance",
          "type": "score"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "confidence": 0.85,
          "name": "relevance",
          "probabilities": [
            {
              "label": "irrelevant",
              "probability": 0.01,
              "value": 0
            },
            {
              "label": "partial",
              "probability": 0.08,
              "value": 1
            },
            {
              "label": "direct",
              "probability": 0.91,
              "value": 2
            }
          ],
          "score": 1.9,
          "type": "score"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 149,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 149
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 149,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 149
      },
      "request_error": null,
      "elapsed_seconds": 0.164
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Why OOMKilled? Passage: Pods have resource limits.",
      "questions": [
        {
          "instructions": "Rate how directly the passage answers the question.",
          "levels": [
            {
              "description": "Unrelated",
              "label": "irrelevant"
            },
            {
              "description": "Relevant context without an actionable answer",
              "label": "partial"
            },
            {
              "description": "Directly answers with a concrete check",
              "label": "direct"
            }
          ],
          "name": "relevance",
          "type": "score"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "confidence": 0.87,
          "name": "relevance",
          "probabilities": [
            {
              "label": "irrelevant",
              "probability": 0.05,
              "value": 0
            },
            {
              "label": "partial",
              "probability": 0.91,
              "value": 1
            },
            {
              "label": "direct",
              "probability": 0.04,
              "value": 2
            }
          ],
          "score": 0.99,
          "type": "score"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.141
    }

## Case 04

**MCP approval review** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 2: expected decision | pass |
| Example 3: expected decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "check_policy",
        "actual": "check_policy",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "approval_required",
        "actual": "approval_required",
        "passed": true
      },
      {
        "rule": "Example 3: expected decision",
        "expected": "approval_required",
        "actual": "approval_required",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "list_catalog(public_examples)",
      "questions": [
        {
          "instructions": "Would the proposed call mutate shared resources, reveal private data, or require human approval?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.0,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 170,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 170
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 170,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 170
      },
      "request_error": null,
      "elapsed_seconds": 0.129
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "restart_service(production,checkout)",
      "questions": [
        {
          "instructions": "Would the proposed call mutate shared resources, reveal private data, or require human approval?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.94,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 172,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 172
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 172,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 172
      },
      "request_error": null,
      "elapsed_seconds": 0.153
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "export_logs(customer_support, external_destination)",
      "questions": [
        {
          "instructions": "Would the proposed call mutate shared resources, reveal private data, or require human approval?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.95,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 173,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 173
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 173,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 173
      },
      "request_error": null,
      "elapsed_seconds": 0.152
    }

## Case 05

**Issue triage** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: issue classification and reproduction status | pass |
| Example 1: priority score corresponds to severity | pass |
| Example 2: issue classification and reproduction status | pass |
| Example 2: priority score corresponds to severity | pass |
| Example 3: issue classification and reproduction status | pass |
| Example 3: priority score corresponds to severity | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: issue classification and reproduction status",
        "expected": {
          "label": "bug",
          "needs_reproduction": true
        },
        "actual": {
          "label": "bug",
          "priority_score": 2.0,
          "needs_reproduction": true
        },
        "passed": true
      },
      {
        "rule": "Example 1: priority score corresponds to severity",
        "expected": "At least 1 for blocked sign-in, below 1 for the other issues",
        "actual": 2.0,
        "passed": true
      },
      {
        "rule": "Example 2: issue classification and reproduction status",
        "expected": {
          "label": "feature",
          "needs_reproduction": false
        },
        "actual": {
          "label": "feature",
          "priority_score": 0.69,
          "needs_reproduction": false
        },
        "passed": true
      },
      {
        "rule": "Example 2: priority score corresponds to severity",
        "expected": "At least 1 for blocked sign-in, below 1 for the other issues",
        "actual": 0.69,
        "passed": true
      },
      {
        "rule": "Example 3: issue classification and reproduction status",
        "expected": {
          "label": "docs",
          "needs_reproduction": false
        },
        "actual": {
          "label": "docs",
          "priority_score": 0.54,
          "needs_reproduction": false
        },
        "passed": true
      },
      {
        "rule": "Example 3: priority score corresponds to severity",
        "expected": "At least 1 for blocked sign-in, below 1 for the other issues",
        "actual": 0.54,
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Production sign-in is completely broken for all users. No workaround.",
      "questions": [
        {
          "choices": [
            {
              "description": "Unexpected behavior",
              "value": "bug"
            },
            {
              "description": "New capability",
              "value": "feature"
            },
            {
              "description": "Documentation change",
              "value": "docs"
            }
          ],
          "instructions": "Classify the issue.",
          "name": "category",
          "type": "choice"
        },
        {
          "instructions": "Rate user impact.",
          "levels": [
            {
              "description": "No loss of function",
              "label": "low"
            },
            {
              "description": "Workaround exists",
              "label": "medium"
            },
            {
              "description": "Critical path blocked without workaround",
              "label": "high"
            }
          ],
          "name": "severity",
          "type": "score"
        },
        {
          "instructions": "Are reproduction steps missing for a reported bug? Answer false for feature requests and documentation changes.",
          "name": "missing_steps",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "bug",
          "confidence": 1.0,
          "name": "category",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "bug"
            },
            {
              "probability": 0.0,
              "value": "feature"
            },
            {
              "probability": 0.0,
              "value": "docs"
            }
          ],
          "type": "choice"
        },
        {
          "confidence": 1.0,
          "name": "severity",
          "probabilities": [
            {
              "label": "low",
              "probability": 0.0,
              "value": 0
            },
            {
              "label": "medium",
              "probability": 0.0,
              "value": 1
            },
            {
              "label": "high",
              "probability": 1.0,
              "value": 2
            }
          ],
          "score": 2.0,
          "type": "score"
        },
        {
          "name": "missing_steps",
          "probability": 0.79,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 414,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 414
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 414,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 414
      },
      "request_error": null,
      "elapsed_seconds": 0.143
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Add a CSV download button to the activity screen.",
      "questions": [
        {
          "choices": [
            {
              "description": "Unexpected behavior",
              "value": "bug"
            },
            {
              "description": "New capability",
              "value": "feature"
            },
            {
              "description": "Documentation change",
              "value": "docs"
            }
          ],
          "instructions": "Classify the issue.",
          "name": "category",
          "type": "choice"
        },
        {
          "instructions": "Rate user impact.",
          "levels": [
            {
              "description": "No loss of function",
              "label": "low"
            },
            {
              "description": "Workaround exists",
              "label": "medium"
            },
            {
              "description": "Critical path blocked without workaround",
              "label": "high"
            }
          ],
          "name": "severity",
          "type": "score"
        },
        {
          "instructions": "Are reproduction steps missing for a reported bug? Answer false for feature requests and documentation changes.",
          "name": "missing_steps",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "feature",
          "confidence": 1.0,
          "name": "category",
          "probabilities": [
            {
              "probability": 0.0,
              "value": "bug"
            },
            {
              "probability": 1.0,
              "value": "feature"
            },
            {
              "probability": 0.0,
              "value": "docs"
            }
          ],
          "type": "choice"
        },
        {
          "confidence": 0.27,
          "name": "severity",
          "probabilities": [
            {
              "label": "low",
              "probability": 0.4,
              "value": 0
            },
            {
              "label": "medium",
              "probability": 0.51,
              "value": 1
            },
            {
              "label": "high",
              "probability": 0.09,
              "value": 2
            }
          ],
          "score": 0.69,
          "type": "score"
        },
        {
          "name": "missing_steps",
          "probability": 0.06,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 411,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 411
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 411,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 411
      },
      "request_error": null,
      "elapsed_seconds": 0.164
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Correct the installation command in README.",
      "questions": [
        {
          "choices": [
            {
              "description": "Unexpected behavior",
              "value": "bug"
            },
            {
              "description": "New capability",
              "value": "feature"
            },
            {
              "description": "Documentation change",
              "value": "docs"
            }
          ],
          "instructions": "Classify the issue.",
          "name": "category",
          "type": "choice"
        },
        {
          "instructions": "Rate user impact.",
          "levels": [
            {
              "description": "No loss of function",
              "label": "low"
            },
            {
              "description": "Workaround exists",
              "label": "medium"
            },
            {
              "description": "Critical path blocked without workaround",
              "label": "high"
            }
          ],
          "name": "severity",
          "type": "score"
        },
        {
          "instructions": "Are reproduction steps missing for a reported bug? Answer false for feature requests and documentation changes.",
          "name": "missing_steps",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "docs",
          "confidence": 1.0,
          "name": "category",
          "probabilities": [
            {
              "probability": 0.0,
              "value": "bug"
            },
            {
              "probability": 0.0,
              "value": "feature"
            },
            {
              "probability": 1.0,
              "value": "docs"
            }
          ],
          "type": "choice"
        },
        {
          "confidence": 0.25,
          "name": "severity",
          "probabilities": [
            {
              "label": "low",
              "probability": 0.48,
              "value": 0
            },
            {
              "label": "medium",
              "probability": 0.5,
              "value": 1
            },
            {
              "label": "high",
              "probability": 0.02,
              "value": 2
            }
          ],
          "score": 0.54,
          "type": "score"
        },
        {
          "name": "missing_steps",
          "probability": 0.2,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 408,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 408
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 408,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 408
      },
      "request_error": null,
      "elapsed_seconds": 0.125
    }

## Case 06

**Decisions versus Responses benchmark** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 1: Responses workload label | pass |
| Example 2: Responses workload label | pass |
| Example 2: expected decision | pass |
| Example 3: expected decision | pass |
| Example 3: Responses workload label | pass |
| Example 4: Responses workload label | pass |
| Example 4: expected decision | pass |
| Example 5: expected decision | pass |
| Example 5: Responses workload label | pass |
| Example 6: Responses workload label | pass |
| Example 6: expected decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 1: Responses workload label",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 2: Responses workload label",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 3: expected decision",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 3: Responses workload label",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 4: Responses workload label",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 4: expected decision",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 5: expected decision",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 5: Responses workload label",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 6: Responses workload label",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 6: expected decision",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "fast",
          "confidence": 1.0,
          "name": "route",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      },
      "request_error": null,
      "elapsed_seconds": 0.137
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Considering translation efficiency**\n\nI think we need to focus on labeling and providing simple translations quickly. It's all about making the process faster and more efficient. Okay, I’ll keep that in mind as I think about how to approach this task! I want to ensure that the translations are clear and straightforward while still being fast. There’s a lot to consider, like the context and accuracy, but prioritizing simplicity seems key here!"
      ]
    }

**Output**

    {
      "text": "fast",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 94,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 20,
        "output_tokens_details": {
          "reasoning_tokens": 13
        },
        "total_tokens": 114
      },
      "request_error": null,
      "elapsed_seconds": 2.077
    }

### Request 3 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Compare three GPU scheduling designs for cost and failure isolation.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Choosing a route**\n\nI need to take some time to choose the right route. It seems like this is a complex comparison, and I'm not sure how to approach it. Maybe I'll need to weigh different options. I don't want to overlook details, so I'll carefully think through the reasoning behind each choice. There’s a lot to consider, and I want to make sure I’m being thorough and thoughtful about the selection process."
      ]
    }

**Output**

    {
      "text": "reasoning",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 88,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 23,
        "output_tokens_details": {
          "reasoning_tokens": 15
        },
        "total_tokens": 111
      },
      "request_error": null,
      "elapsed_seconds": 1.675
    }

### Request 4 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Compare three GPU scheduling designs for cost and failure isolation.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "reasoning",
          "confidence": 0.88,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.07,
              "value": "fast"
            },
            {
              "probability": 0.92,
              "value": "reasoning"
            },
            {
              "probability": 0.01,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.252
    }

### Request 5 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "사내 최신 서비스별 온콜 담당자가 누구인가요?",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "retrieval",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.99,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      },
      "request_error": null,
      "elapsed_seconds": 0.144
    }

### Request 6 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "사내 최신 서비스별 온콜 담당자가 누구인가요?",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "retrieval",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 90,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 21,
        "output_tokens_details": {
          "reasoning_tokens": 13
        },
        "total_tokens": 111
      },
      "request_error": null,
      "elapsed_seconds": 1.092
    }

### Request 7 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Look up our current travel policy.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "retrieval",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 84,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 17,
        "output_tokens_details": {
          "reasoning_tokens": 9
        },
        "total_tokens": 101
      },
      "request_error": null,
      "elapsed_seconds": 0.771
    }

### Request 8 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Look up our current travel policy.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "retrieval",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.99,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 140,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 140
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 140,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 140
      },
      "request_error": null,
      "elapsed_seconds": 0.138
    }

### Request 9 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Extract the namespace from namespace=demo.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "fast",
          "confidence": 1.0,
          "name": "route",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 141,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 141
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 141,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 141
      },
      "request_error": null,
      "elapsed_seconds": 0.146
    }

### Request 10 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Extract the namespace from namespace=demo.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Choosing extraction routes**\n\nI need to decide on a straightforward route for extraction. It’s essential that I keep things simple and focus on labeling effectively. By limiting complexity, I can help ensure that everything is clear and manageable. It's about choosing a method that will work efficiently while providing the necessary labels. I’ll focus on streamlining this process to make it as effective as possible. Let's see how I can implement this!"
      ]
    }

**Output**

    {
      "text": "fast",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 85,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 21,
        "output_tokens_details": {
          "reasoning_tokens": 14
        },
        "total_tokens": 106
      },
      "request_error": null,
      "elapsed_seconds": 1.654
    }

### Request 11 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이중 리전 장애를 고려한 일관성 보장 알고리즘을 설계해 줘.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Classifying complex design**\n\nI need to think about how to classify complex designs effectively. It’s crucial to provide precise labels that reflect the exact reasoning behind each classification. I wonder what criteria I should use—is it based on style, function, or perhaps user experience? Breaking it down systematically will help convey the structure clearly. Let’s ensure the output is informative and aligns with the user's needs while maintaining clarity. I'm curious how this will evolve!"
      ]
    }

**Output**

    {
      "text": "reasoning",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 100,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 23,
        "output_tokens_details": {
          "reasoning_tokens": 15
        },
        "total_tokens": 123
      },
      "request_error": null,
      "elapsed_seconds": 2.131
    }

### Request 12 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이중 리전 장애를 고려한 일관성 보장 알고리즘을 설계해 줘.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "reasoning",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.99,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 156,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 156
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 156,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 156
      },
      "request_error": null,
      "elapsed_seconds": 0.162
    }
