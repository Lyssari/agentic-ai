# Spec: POST /chat

## Goal
Provide API to Ollama's chat functionality

## Request
POST /chat with JSON:
{"messages": [{"role": "user", "content": "hi"}], "model": "llama3.2:3b"}

- messages: the whole conversation so far, oldest first. Each item has role and content. Required, with at least one item.
- model: optional; defaults to llama3.2:3b.

## Response
200 with JSON: {"reply": "<the model's answer>", "model": "<model used>"}

## Errors
- messages missing or empty → 422 (FastAPI's validation error)
- Ollama not running → 503 {"detail": "Can't reach Ollama. Is it running?"}
- Ollama answers with an error (for example, the model isn't installed) → 502 {"detail": "Ollama error: <Ollama's message>"}

## Constraints
- Call Ollama's /api/chat as described in docs/ollama-chat-notes.md, with "stream": false.
- Use requests; add it to requirements.txt if it isn't there yet. No other new dependencies.
- Don't change /health, /echo, or /models.
- The server doesn't store the conversation. The client sends the full history each time.
- Make sure Python code is clean and follows conventions

## Out of scope
Streaming replies, saving conversations, a web page for chatting.

## Done when
We can test the API and gives us all the successful responses we want