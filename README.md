# LLM Context Window Packing Planner

**GOVIND AI LABS — Govind Singh Kushwah**

Plan ordered context inclusion using caller-supplied token counts and reserved system/output capacity.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Verification

9 actual local tests passed; the CLI example matched expected output. See TEST_REPORT.txt. GitHub CI configured, not remotely verified. Invalid inputs exit 2.

## Scope and Limitations

Fictional data only. Greedy ordered inclusion, not tokenization or optimal packing; counts must include caller-defined overhead.

## Research Context and Attribution

- [ollama/ollama](https://github.com/ollama/ollama) — previously reported license metadata: MIT; research reference only.
- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — previously reported license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
