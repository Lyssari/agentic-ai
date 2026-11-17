## chat-web - Kathleen Anderson, CIS 282

- Details: FastAPI application that accepts a message and returns the message and character length of message
- To Run App: uvicorn main:app --reload
- Run the tests: python -m pytest
- Then open http://127.0.0.1:8000/ for the chat page.

The `POST /chat` endpoint forwards the supplied conversation to Ollama's `/api/chat`
endpoint with streaming disabled. It returns the assistant reply and model name.
The model defaults to `llama3.2:3b`; Ollama must be running at `localhost:11434`.
