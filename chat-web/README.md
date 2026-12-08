## chat-web - Kathleen Anderson, CIS 282

- Details: FastAPI application that accepts chat message and returns responses from Ollama. Users can select a model and choose a response level of Beginner, Intermediate or Advanced.  The selected level is sent with each chat request so the response coresponds to their selected response level.
- To Run App: uvicorn main:app --reload
- Run the tests: python -m pytest
- Then open http://127.0.0.1:8000/ for the chat page.

The `POST /chat` endpoint forwards the supplied conversation to Ollama's `/api/chat`
endpoint with streaming disabled. It returns the assistant reply and model name.
The model defaults to `llama3.2:3b`; Ollama must be running at `localhost:11434`.
