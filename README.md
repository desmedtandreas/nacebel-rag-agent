# nacebel-rag-agent

An AI agent that classifies Belgian companies into a **NACEBEL code** based on the text of their website.

NACEBEL is the Belgian version of the European NACE classification of economic activities. Every
enterprise in the Crossroads Bank for Enterprises (KBO/BCE) is registered with one or more codes, but
these are often outdated or too generic. This project tests whether a retrieval-augmented agent can
assign the right code directly from what a company says about itself.

## How it works (planned)

1. **Retrieve**: search a vector store of NACEBEL code descriptions for the codes closest to the website text.
2. **Choose**: let Claude pick the best-fitting code from those candidates and explain why.
3. **Retry**: if the agent is unsure, it reformulates the query and searches again.

## Background

This project builds on my co-authored master thesis, which classified 643,640 Belgian enterprises
with an LLM-assisted pipeline: website crawling, Qwen2.5-7B summaries, then clustering. The thesis
grouped similar companies together; this project instead compares each company directly with the
official definition of every NACEBEL code, and explains its choice.

## Evaluation plan

Every approach is measured on the same labelled test set (a sample of the thesis data, with codes
from the KBO), using sector-level accuracy and top-5 accuracy. Each step up the ladder adds exactly
one capability, so the results show what each part contributes:

| # | Approach | Knows the real code list | Reasons | Recovers from bad search results | Accuracy | Top-5 |
|---|---|:---:|:---:|:---:|---|---|
| 1 | Search only: take the closest NACEBEL description | ✅ | ❌ | ❌ | to be measured | to be measured |
| 2 | Claude only: ask for the code, no lookup | ❌ | ✅ | ❌ | to be measured | to be measured |
| 3 | RAG: search top-5, Claude chooses and explains | ✅ | ✅ | ❌ | to be measured | to be measured |
| 4 | Agent: like 3, but searches again when unsure | ✅ | ✅ | ✅ | to be measured | to be measured |

KBO codes are not always correct themselves. A small gold set of manually verified companies is
used to check how reliable the labels are, and to measure the approaches on clean data.

## Stack

- **Python 3.14**, managed with [uv](https://docs.astral.sh/uv/)
- **Claude API** (`anthropic`, `langchain-anthropic`), using `claude-haiku-5-5` during development
- **LangGraph** for the agent flow
- **ChromaDB** as vector store
- Later: **FastAPI**, **Docker**, deployment on **Azure**

## Roadmap

- [x] **Phase 1: Setup.** Project structure, dependencies, first API call
- [ ] **Phase 2: Data.** Load the labelled thesis data and the NACEBEL descriptions
- [ ] **Phase 3: RAG.** Index the NACEBEL descriptions and test retrieval quality
- [ ] **Phase 4: Agent.** LangGraph flow (retrieve, choose, retry)
- [ ] **Phase 5: Evaluation and deployment.** Baseline ladder and gold set, LLM-as-a-judge for the explanations, then FastAPI, Docker and Azure

## Getting started

Requirements: [uv](https://docs.astral.sh/uv/getting-started/installation/) and an
[Anthropic API key](https://console.anthropic.com/).

```bash
git clone <this-repo>
cd nacebel-rag-agent
uv sync                                   # creates .venv with the pinned dependencies
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
uv run hello.py                           # checks that the setup and API key work
```

The `.env` file is git-ignored; never commit your API key.
