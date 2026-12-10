# Ops Sentinel

An AI-powered, read-only SRE investigation agent. Current stage: day 1 spike
(one agent, one fake tool, traced with Sentry).

## Requirements

- Python 3.12+
- [Ollama](https://ollama.com/) running natively (not in Docker)
- A Sentry project (platform: Python)

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then set SENTRY_DSN
ollama pull qwen3.5:9b
```

Set the Ollama context length to at least 16k (Ollama app settings, or
`OLLAMA_CONTEXT_LENGTH=16384 ollama serve`). A small context silently truncates
agent conversations. Check the active value with `ollama ps`.

## Run

```bash
python spike.py
MODEL=groq:openai/gpt-oss-120b python spike.py   # needs GROQ_API_KEY in .env
```

In Sentry, the trace should show `invoke_agent ops-sentinel` containing a model
call, `execute_tool check_service_health`, and a second model call.
