# nacebel-rag-agent

## Goal
Portfolio project to show hands-on AI engineering skills (RAG, agents, evaluation, deployment)
for junior AI engineer applications (Faktion, later ML6).

The agent classifies a Belgian company into a NACEBEL code from its website text:
1. retrieve the most relevant NACEBEL code descriptions (RAG, vector store),
2. let Claude choose the best code and explain why,
3. search again if the agent is unsure.

## Background and evaluation
Builds on my co-authored master thesis: LLM-assisted pipeline (website crawling, Qwen2.5-7B via
Ollama for summaries, then clustering) on 643,640 enterprises. The thesis evaluation is lost and
was weak, so its scores (72% / 84%) are NOT a baseline: never present them as one.
The labelled thesis data (KBO codes, NACEBEL 2025) may be used in this public repo; the
summaries are being rerun.

Instead, measure a ladder of baselines on the same test set (sector-level accuracy + top-5):
1. search only (closest description), 2. Claude only (no lookup),
3. RAG (top-5 search, Claude chooses), 4. full agent (searches again when unsure).
Plus a small manually verified gold set, because KBO labels are noisy.

## Stack
- Python, managed with uv
- Claude API (anthropic, langchain-anthropic), model: claude-haiku-5-5 for development
- LangGraph for the agent
- ChromaDB as vector store
- Later: FastAPI, Docker, deployment on Azure

## Phases
1. Setup (repo, uv, API key, hello world)
2. Data: load thesis data and NACEBEL descriptions
3. RAG: index NACEBEL descriptions, test retrieval
4. Agent: LangGraph flow (retrieve, choose, retry)
5. Evaluation (baseline ladder + gold set, LLM-as-a-Judge for explanations), then FastAPI, Docker, Azure

## How to work with me
- I write the code myself to learn. Guide me in small, jargon-free steps.
  Explain the why, then leave the real design decisions and core logic for me to write.
- Communicate in Dutch; code, comments and README in English.
- Never put the API key or .env in git.
- Commits: I make them myself. No Claude attribution or co-author lines, no extra branches.
