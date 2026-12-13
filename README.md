# Context Engineering Patterns

**Practical patterns and runnable Python examples for building reliable AI agent context.**

Context engineering is the discipline of assembling, budgeting, retrieving, storing, validating, and observing the information an AI system receives. This repository provides small, dependency-light implementations of production-minded patterns for agent memory, state management, retrieval, and context-window planning.

> By [Dibyendu Banerjee](https://github.com/dibyendu-banerjee), software engineer and strategic cloud, data and AI architect with 20+ years of IT experience.

## Why context engineering matters

Most agent failures are not only model failures. They can come from stale state, missing evidence, contradictory instructions, oversized prompts, weak retrieval, or unbounded tool output. Context engineering addresses these system-level risks by keeping the model's working memory useful, bounded, traceable, and authorized.

## Patterns

| Pattern | Purpose | Implementation |
|---|---|---|
| Context budgeting | Reserve tokens for system guidance and recent state | [`src/context_budget.py`](src/context_budget.py) |
| Sliding memory | Preserve recent turns while bounding retained context | [`src/memory.py`](src/memory.py) |
| Scoped retrieval | Rank evidence before it enters the model context | [`src/retrieval.py`](src/retrieval.py) |
| Prompt assembly | Combine instructions, state, evidence, and user intent safely | [`src/prompt.py`](src/prompt.py) |

## Quick start

Requirements: Python 3.10 or later. The core examples use only the Python standard library.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python examples/run_patterns.py
python -m pytest -q
```

## Runnable architecture example

```text
User intent
    |
    v
Authorize scope --> Retrieve evidence --> Rank and filter
    |                    |
    v                    v
Load memory ----> Budget context ----> Assemble prompt
                                         |
                                         v
                                  Model response
                                         |
                                         v
                              Update state and trace
```

The example flow is intentionally provider-neutral. Replace the prompt adapter with your LLM SDK, vector database, or retrieval service while keeping the contracts clear.

## Related repositories

- [Building Intelligent Agents](https://github.com/dibyendu-banerjee/building-intelligent-agents) - agent loops, MCP, skills, orchestration, observability, and evaluation
- [Theory and Practice of AI](https://github.com/dibyendu-banerjee/theory-practice-ai) - machine learning, deep learning, NLP, generative AI, and agentic AI resources
- [Python for Data Engineering](https://github.com/dibyendu-banerjee/python-for-data-engineers) - reliable Python pipelines and data operations

## License

MIT License.
