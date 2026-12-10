# nacebel-rag-agent

## Goal
Portfolio project to show hands-on AI engineering skills (RAG, agents, evaluation, deployment)
for junior AI engineer applications (Faktion, later ML6).

The agent classifies a Belgian company into a NACEBEL code from its website text:
1. retrieve the most relevant NACEBEL code descriptions (RAG, vector store),
2. let Claude choose the best code and explain why,
3. search again if the agent is unsure.

## Baseline to beat
My co-authored master thesis: LLM-assisted pipeline (website crawling, Qwen2.5-7B via Ollama
for summaries, then clustering) on 643,640 enterprises: 72% sector-level accuracy, 84% top-5.
The labelled thesis data may be used in this public repo.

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
5. Evaluation (accuracy vs. thesis baseline, LLM-as-a-Judge for explanations), then FastAPI, Docker, Azure

## How to work with me
- I write the code myself to learn. Guide me in small, jargon-free steps.
  Explain the why, then leave the real design decisions and core logic for me to write.
- Communicate in Dutch; code, comments and README in English.
- Never put the API key or .env in git.
- Commits: I make them myself. No Claude attribution or co-author lines, no extra branches.
