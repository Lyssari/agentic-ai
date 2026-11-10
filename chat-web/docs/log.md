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

## 2026-11-09 - Page Plan Step 2: Page Structure
- Request: Complete only step 2 of `docs/page-plan.md`; do not commit.
- Changed: Added `static/index.html` with a model selector, conversation area, message input, Send and New chat buttons, and status/error regions. Marked step 2 complete in `docs/page-plan.md`.
- Check: Started Uvicorn and requested `/`; it returned HTTP 200 and contained all seven expected page controls/regions.
- Next: Step 3, style the page.

## 2026-11-09 - Page Plan Step 3: Page Styling
- Request: Complete only step 3 of `docs/page-plan.md`; do not commit.
- Changed: Added `static/style.css` with a responsive layout, readable conversation area, clear controls, and visible keyboard focus. Linked the stylesheet from `static/index.html` so the styles load. Marked step 3 complete in `docs/page-plan.md`.
- Check: Started the app with the project virtual environment. `/` and `/static/style.css` returned HTTP 200, `/docs` returned HTTP 200, and `/openapi.json` still listed `/health`, `/echo`, `/models`, and `/chat`. `/health` and `/models` also returned HTTP 200. I did not inspect the rendered page in a browser.
- Next: Step 4, load the installed models into the selector.

## 2026-11-09 - Page Plan Step 4: Load Installed Models
- Request: Complete only step 4 of `docs/page-plan.md`; do not commit.
- Changed: Added `static/app.js` to fetch `/models`, add returned names to the model selector, and show loading, empty-list, and error feedback. Added the deferred script reference to `static/index.html` and marked step 4 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. Ran Uvicorn and confirmed `/`, `/static/app.js`, and `/docs` returned HTTP 200; `/openapi.json` still listed `/health`, `/models`, `/echo`, and `/chat`. `/models` returned `{"models":["llama3.2:3b"]}`, and a Node runtime check confirmed that name was added to the selector.
- Next: Step 5, display messages as plain text.

## 2026-11-09 - Page Plan Step 5: Display Messages as Plain Text
- Request: Complete only step 5 of `docs/page-plan.md`; do not commit.
- Changed: Added browser-side conversation state and a renderer in `static/app.js` that builds message elements and assigns speaker and message text with `textContent`. Styled user and model messages and preserved typed line breaks in `static/style.css`. Marked step 5 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. A Node DOM mock rendered user text `<i>hi</i>` literally and rendered both user and model messages; the source contains no `innerHTML`. Checked the running app at port 8765: `/`, `/static/app.js`, and `/docs` returned HTTP 200, `/health` returned `{"status":"ok"}`, `/echo` returned `{"message":"hi","length":2}`, and OpenAPI still listed `/health`, `/models`, `/echo`, and `/chat`.
- Next: Step 6, send a message and show the reply.

## 2026-11-09 - Page Plan Step 6: Send a Message and Show the Reply
- Request: Complete only step 6 of `docs/page-plan.md`; do not commit.
- Changed: Connected the Send button in `static/app.js` to POST `/chat` with the current user message and selected model. The page appends the user message and assistant reply to the conversation after a successful response. Marked step 6 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. A Node DOM/fetch mock confirmed the Send click sends only the current message and selected model, then renders both the user message and reply. Uvicorn served `/`, `/static/app.js`, and `/docs` with HTTP 200; `/health`, `/echo`, and `/models` returned successful responses, and OpenAPI still listed `/health`, `/echo`, `/models`, and `/chat`.
- Next: Step 7, send conversation history with each request.

## 2026-11-09 - Page Plan Step 7: Continue the Conversation with History
- Request: Complete only step 7 of `docs/page-plan.md`; do not commit.
- Changed: Updated `static/app.js` so each `/chat` request includes the existing conversation and the current user message. History is still updated only after a successful reply. Marked step 7 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. A Node DOM/fetch mock confirmed the first request includes the first user message and the second includes the earlier user message, assistant reply, and follow-up. Uvicorn served `/`, `/static/app.js`, `/docs`, and `/openapi.json` with HTTP 200; OpenAPI still listed `/health`, `/echo`, `/models`, and `/chat`. `/health` and `/echo` returned successful responses.
- Next: Step 8, support keyboard sending and busy feedback.

## 2026-11-09 - Page Plan Step 8: Keyboard Sending and Busy Feedback
- Request: Complete only step 8 of `docs/page-plan.md`; do not commit.
- Changed: Added Enter-to-send and preserved Shift+Enter for a newline in `static/app.js`. The Send button is disabled while a request is pending, repeated sends are ignored, and the status region displays "Working..." until the request finishes. Added an accessible keyboard shortcut hint in `static/index.html` and styled it in `static/style.css`. Marked step 8 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. A Node DOM/fetch mock confirmed Shift+Enter was left alone, Enter prevented a newline and started one request, another Enter was ignored while pending, and the Send button/status changed back after the reply. At port 8765, `/`, `/static/app.js`, `/static/style.css`, `/docs`, `/openapi.json`, `/health`, `/echo`, and `/models` responded successfully; OpenAPI still listed `/health`, `/models`, `/echo`, and `/chat`.
- Next: Step 9, add New chat behavior.

## 2026-11-09 - Page Plan Step 9: New Chat Behavior
- Request: Complete only step 9 of `docs/page-plan.md`; do not commit.
- Changed: Connected New chat in `static/app.js` to clear browser-side conversation history and redraw the empty conversation without refreshing. Disabled New chat while a reply is pending so that an active response cannot repopulate the conversation after it is cleared. Marked step 9 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. A Node DOM/fetch mock confirmed New chat clears the conversation display and that the following `/chat` request contains no messages from the prior conversation. Uvicorn served `/`, `/static/app.js`, and `/docs` with HTTP 200; `/health` and `/echo` returned expected data, and OpenAPI still listed `/health`, `/echo`, `/models`, and `/chat`.
- Next: Step 10, handle request failures.

## 2026-11-09 - Page Plan Step 10: Handle Request Failures
- Request: Complete only step 10 of `docs/page-plan.md`; do not commit.
- Changed: Updated `static/app.js` to show the API's error detail when `/chat` returns an error, use a clear fallback for unreadable error responses, and explain when the browser cannot reach the chat service. Failed messages stay out of conversation history because history is updated only after a valid successful reply. Marked step 10 complete in `docs/page-plan.md`.
- Check: `node --check static/app.js` passed. A Node DOM/fetch mock confirmed a 503 error is displayed, the failed message is not rendered or saved in history, and a retry succeeds with the earlier failure absent from its history. The running app at port 8765 served `/`, `/static/app.js`, and `/docs` with HTTP 200; `/health` and `/echo` returned expected results, and OpenAPI listed `/health`, `/models`, `/echo`, and `/chat`.
- Next: Step 11, final verification of the page and routes.

## 2026-11-09 - Page Plan Step 11: Final Verification
- Request: Complete only step 11 of `docs/page-plan.md`; do not commit.
- Changed: Marked step 11 complete in `docs/page-plan.md` and recorded verification here. No application code changed.
- Check: Started Uvicorn on port 8765. `/`, `/static/app.js`, `/static/style.css`, `/docs`, and `/openapi.json` returned HTTP 200. OpenAPI still listed `/health`, `/echo`, `/models`, and `/chat`. `/health` returned `{"status":"ok"}`, `/echo` returned `{"message":"hi","length":2}`, and `/models` returned the installed `llama3.2:3b`. Two real `/chat` requests confirmed the follow-up reply recalled the earlier code word `copper fox`.
- Next: Page plan complete.
