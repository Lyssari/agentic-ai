## 2026-10-27 — Add GET /health
- First prompt: Goal: Create main.py with a FastAPI app that has one route, GET /health,
returning {"status": "ok"}.
Constraints: Use only fastapi and uvicorn. No other files except
requirements.txt listing those two packages. Don't run anything.
Done when: I can start it with `uvicorn main:app --reload` and
http://127.0.0.1:8000/health shows {"status":"ok"}.
- Turns: 3 · New thread: yes
- Approvals: approved 0 commands, denied 0
- I checked: /health that status was ok 
- Next time: Document the work as I go instead of all at the end.

## 2026-10-27 — Add POST /echo
- First prompt: Goal: Add a POST /echo to my application that returns the original message along with character length
Constraints: Use a Pydantic model. Do not add any new packages.  Keep the existing GET /health as is
Done When: can be checked in /docs, {"message": "hi"}	200, {"message": "hi", "length": 2}
{}	422, "Field required"
{"message": 5}	422, "Input should be a valid string"
- Turns: 3 · New thread: yes
- Approvals: approved 0 commands, denied 0
- I checked: /docs try-it-out, 200 with {"message":"hi"}, 422 with {}
- Next time: Be more specific in my prompt and document what I entered.

## 2026-10-27 — AGENTS.md Discovery
- First prompt: How do I run this project, and what rules should you follow when you change it? Don't change any files.
- Turns: 1 · New thread: yes
- Approvals: approved 0 commands, denied 0
- I checked: Codex explained how to run the project and guessed at rules. It found no AGENTS.md, README, or other project-specific contribution instructions. When changing it, it should follow my instructions, keep changes focused, and preserve the existing FastAPI behavior and request/response shapes unless I ask it to change them. It did not change any files.
- Next time: Add project rules sooner.

## 2026-10-27 — AGENTS.md Memory Test
- First prompt: How do I run this project, and what rules should you follow when you change it? Don't change any files.
- Turns: 1 · New thread: yes
- Approvals: approved 0 commands, denied 0
- I checked: Codex listed the run command and rules from AGENTS.md after I created the file
- Next time: Add rules to AGENTS.md

## 2026-10-28 — Third Route - Installed Ollama Models
- First prompt: Goal: Add new fastAPI route GET /models to main.py that gets installed model names from Ollama's http://localhost:11434/api/tags
Constraints: Return {"models": ["llama3.2:3b", ...]} with model names only. If Ollama is unavailable, return HTTP 503 with clear message ("Can't reach Ollama. Is it running?") not a crash or a 500. Do not break existing routes.
Done When: GET /models returns installed model names when Ollama is running, returns 503 when stoppped & app still starts with existing routes working.
- Turns: 1 · New thread: yes
- Approvals: approved 0 commands, denied 0
- I checked: It starts with uvicorn main:app --reload, browser check at http://127.0.0.1:8000/models shows {"models":["llama3.2:3b"]}. With Ollama quit, browser shows {"detail":"Can't reach Ollama. Is it running?"}
- Context left at end:  Added GET /models in [main.py (line 20)](/D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/main.py:20). It returns model names from Ollama’s tags endpoint, and maps connection or response errors to HTTP 503 with the requested message. Existing /health and /echo routes are unchanged. 
The syntax check passed. I couldn’t run the app or exercise the endpoint because FastAPI isn’t installed in the current Python environment.
- Next time: I should open a new visual code in chat-web and pip install -r requirements.txt

## 2026-11-02 — Fourth Route - POST /chat (Codex)
- Branch: codex-chat
- First prompt: Goal: Implement POST /chat as described in docs/chat-spec.md. Follow AGENTS.md. When you finish, list every file you changed and why. Don't commit.
- Turns: 1 · New thread: yes
- Approvals: approved 0 commands, denied 0
- I checked: Installed requirements with pip install -r requirements.txt, started app with uvicorn main:app --reload, and tested successful chat requests, conversation history, validation of empty message lists, invalid model names, and Ollama unavailable scenarios. Existing /health, /echo, and /models routes continued working.
- Context left at end:  Implemented POST /chat with validation requiring at least one message, default model llama3.2:3b, non-streaming requests to Ollama, HTTP 503 for connection failures, and HTTP 502 for Ollama errors. Modified main.py, requirements.txt, and README.md. Verified OpenAPI/docs, validation behavior, mocked success and failure paths, and existing routes. No commit was made.
- Next time: I should spend more time evaluating what was added to the code to understand better

## 2026-11-02 — Fourth Route - POST /chat (VS-Code Chat)
- Branch: vscode-chat
- First prompt: Goal: Implement POST /chat as described in docs/chat-spec.md. Follow AGENTS.md. When you finish, list every file you changed and why. Don't commit.
- Turns: 8 · New thread: yes
- Approvals: approved 4 actions, denied 0 (Create Virtual Environment, ad-hoc Python checks ×3, run pwsh command)
- I checked: Installed requirements with pip install -r requirements.txt, started app with uvicorn main:app --reload, and tested successful chat requests, conversation history, validation of empty message lists, invalid model names, and Ollama unavailable scenarios. Verified app startup and /docs availability. Existing routes remained functional.
- Context left at end:  Implemented POST /chat using the default model llama3.2:3b, non-empty message validation, non-streaming Ollama requests, and required 503/502 error handling. Modified main.py and requirements.txt. Performed mocked validation, success, and error testing. Pylance reported no errors and Uvicorn started successfully. Browser rendering of /docs was not confirmed because the browser check was skipped.
- Next time: I should spend more time evaluating what was added to the code to understand better.

## 2026-11-09 — Build the chat page
- First prompt: Build the chat page described in docs/page-spec.md. Follow AGENTS.md. When you finish, list every file you changed and tell me how to check it. Don't commit.
- Files changed: main.py (serve the page at `/` and static assets at `/static`), static/index.html (chat page structure), static/style.css (responsive readable styling), static/app.js (model loading, conversation history, message sending, errors, and New chat), docs/log.md (record the work and checks).
- I checked: Python compile and JavaScript syntax checks passed. The app started with Uvicorn. HTTP requests to `/`, `/static/style.css`, `/static/app.js`, `/docs`, `/openapi.json`, `/health`, `/echo`, `/models`, and `/chat` succeeded. `/models` listed `llama3.2:3b`; `/echo` returned `{"message":"hi","length":2}`; `/chat` returned `OK` and recalled `Ada` when sent the conversation history. `git diff --check` passed. The UI uses `textContent` for messages and errors.
- Next time: Check the page in a browser at `http://127.0.0.1:8000/` and test the error display with Ollama stopped.
