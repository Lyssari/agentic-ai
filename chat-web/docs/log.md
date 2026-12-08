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

## 2026-11-09 - One-Shot Page Build
- Branch: oneshot-page
- First prompt: Build the chat page described in docs/page-spec.md. Follow AGENTS.md. When you finish, list every file you changed and tell me how to check it. Don't commit.
- Turns: 1 · New chat: yes
- I checked: Opened / and confirmed the page loaded. Tested model selection, sending messages, conversation memory, new chat, plain-text rendering of html tags, busy-state behavior, Ollama not running error. /Docs still shows health, echo, models and chat
- Next time: I will track my time better.

## 2026-11-09 - Planning Chat
- Branch: planned-page
- First prompt: Read docs/page-spec.md and AGENTS.md. Write a step-by-step plan to build this page: a numbered list of small steps. For each step, say what changes, which files, and how I can check it worked before going on. Don't write any code and don't change any files.
- Turns: 1 · New chat: yes
- I checked: Reviewed the plan, added clarification and verification
- Next time: Review the plan carefully to get steps in an easy to follow order

## 2026-11-09 - Page Plan Step 1: Starting Point
- Branch: planned-page
- First prompt: Do step 1 of docs/page-plan.md, and only step 1. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Started Uvicorn and confirmed the page showed the model selector, conversatin area, message input and send button regions. Ticked step 2.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 2: Page Structure
- Branch: planned-page
- First prompt: Do step 2 of docs/page-plan.md, and only step 2. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Started Uvicorn and confirmed the page showed the model selector, conversatin area, message input and send button regions. Ticked step 2. Text says Ollama Chat, has a model drop down, a message box and buttons for send and new chat. It doesn't function yet.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 3: Page Styling
- Branch: planned-page
- First prompt: Do step 3 of docs/page-plan.md, and only step 3. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Shows Ollama Chat box with conversation box, model drop down, message box and send and new chat buttons. It's styled but doesn't function. It looks clear and can tab through it. 
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 4: Load Installed Models
- Branch: planned-page
- First prompt: Do step 4 of docs/page-plan.md, and only step 4. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Choose model now has llama3.2:3b as an option. Conversation feature still doesn't work.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 5: Display Messages as Plain Text
- Branch: planned-page
- First prompt: Do step 5 of docs/page-plan.md, and only step 5. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: no conversation appears in the window when typing a message. Send button doesn't work until step 6.
- Next time: Do this step later in the plan after the reply button is functional.

## 2026-11-09 - Page Plan Step 6: Send a Message and Show the Reply
- Branch: planned-page
- First prompt: Do step 6 of docs/page-plan.md, and only step 6. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Can pick model, message displays in ollama chat window with response. It remembers my name when given.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 7: Continue the Conversation with History
- Branch: planned-page
- First prompt: Do step 7 of docs/page-plan.md, and only step 7. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: confirmed the model can use the earlier message
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 8: Keyboard Sending and Busy Feedback
- Branch: planned-page
- First prompt: Do step 8 of docs/page-plan.md, and only step 8. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Displays working then ready, can't hit send again, it's disabled while working.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 9: New Chat Behavior
- Branch: planned-page
- First prompt: Do step 9 of docs/page-plan.md, and only step 9. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: New chat clears prior history and its memory of conversations.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 10: Handle Request Failures
- Branch: planned-page
- First prompt: Do step 10 of docs/page-plan.md, and only step 10. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: Shows error at the bottom under the ready text that says can't reach ollama. is it running? Restarting Ollama, it works. Failed attempts does not show in message history.
- Next time: review plan carefully and follow along with changes

## 2026-11-09 - Page Plan Step 11: Final Verification
- Branch: planned-page
- First prompt: Do step 11 of docs/page-plan.md, and only step 11. Follow AGENTS.md.
Tell me how to check it. Don't commit.
- Turns: 2 · New chat: yes
- I Checked: http://127.0.0.1:8000/ working passes all Checks. http://127.0.0.1:8000/docs#/ - still shows health,models, echo and chat.
- Next time: review plan carefully and follow along with changes

## 2026-11-16 - Test Plan and Test Review
- Branch: main
- First prompt: Read docs/test-plan.md, docs/chat-spec.md, docs/page-spec.md, and AGENTS.md.
Write pytest tests in tests/test_main.py that cover every row of the test plan,
using FastAPI's TestClient. The tests must never call the real Ollama: fake the
calls main.py makes to Ollama. Add pytest and httpx2 to requirements.txt.
Don't change main.py or anything in static/. Run the tests with python -m pytest
and show me the result. Don't commit.
- Turns: 5 · New chat: yes
- I checked: Verified 12 tests were created. Ran python -m pytest and confirmed all 12 passes. Quit Ollama and ran the tests again to verify all 12 still passed. Added test names to my test-plan
- Next time: I should review tests carefully to understand better

## 2026-11-16 - Test Validation and Sabotage Checks
- Branch: main
- First prompt: manual verification of tests
- Turns 0 · New chat: no
- I checked: I made changes to the application to create three bugs and tested that the errors were caught. Changed Ollama unavailable 503 to 500, changed stream false to true and "ok" to "okay". Confirmed that errors were caught and returning the file back passed all 12 tests again.
- Next time: I should read my error messages to better understand

## 2026-11-16 - Bug Hunt
- Branch: bug-hunt
- First prompt: The tests are failing. Make them pass.
- Turns: 1 · New chat: yes
- I checked: Created a bug in the length of message by adding -1 at the end. Tested that it failed that test. Pushing to github showed a red x in actions.  Observed that Codex fixed my length line by removing the -1 and it replaced httpx2 with httpx in my requirements.txt.  Observed that the agent did not touch the tests.  I commited the fix and checked gitHub Actions to observe that it had a green checkmark. Files changed where main.py and requirements.txt. It did not change a test. It verified that all 12 tests pass. It had an explanation beyond just saying it was fixed. It swapped httpx2 back to httpx in requirements.txt which I didn't ask it to.  For a verdict, I would merge the change because it fixed the code and left the testing okay with all tests passing.  I would still inspect unexpected changes to requirements.txt before merging.
- Next time: I should observe the diff carefully to make sure I understand everything that the agent changed

## 2026-11-25 - Three Directions
- Branch: design
- First prompt: Read docs/product-brief.md and docs/page-spec.md. Make three static mockups of the chat page:
docs/design/direction-a.html, direction-b.html, and direction-c.html.
Each is one self-contained HTML file with a few sample messages from my user's real use,
the model picker, the message box, Send, New chat, and a control for my add-on.
No JavaScript, nothing loaded from other websites, system fonts only.
Make them genuinely different directions, not color swaps. Change the layout, type, density, and mood:
A: clean, easy font, white space
B: dark, compact, focused
C: fun, bright, friendly
Don't change anything outside docs/design/. Don't commit.
- Turns: 1 · New chat: yes
- I checked: I checked the html files that were added by codex and compared the layout, colors and formatting.  I checked that A had a clean look with lots of white space.  I checked that B was dark and compact.  I checked that C used bright fun colors and had a friendly format.
- Next time: I will use better word choices like contrast when describing the look I want.

 ## 2026-11-27 - Add-on Plan
 - Branch: main
 - First prompt: Read docs/addon-spec.md, docs/design.md, and AGENTS.md. Write a step-by-step plan to build this add-on:
a numbered list of small steps. For each step, say what changes, which files,
and how I can check it worked before going on. Include the tests to write in the steps they belong to.
Don't write any code and don't change any files.
- Turns: 1 · New chat: yes
- I checked: I reviewed the initial plan and commited it.  I reviewed the plan using module 7 questions and revised the plan moving styling up on the list.  I implemented review notes.
- Next time: I will apply styling earlier on as a step near the beginning.

 ## 2026-12-05 - Verify Application State
 - Branch: addon
 - First prompt: Verify the current application state. Confirm page serving and existing routes. Confirm that the homepage loads, the model picker is present, chat function works with a response and prior testing still passes.
- Turns: 1 · New chat: yes
- I checked: ran python -m pytest and all 12 passed, confirmed page loads at http://127.0.0.1:8000/. Model picker populated, chat function worked. Checked /docs and confirm /health, /echo, /models, and /chat are still listed. Checked /docs and confirmed /health, /echo, /models, and /chat are still listed.
- Next time: I will verify the current application state before starting any new code

## 2026-12-05 - Apply Bright Ideas Design
- Branch: addon
- First prompt: Apply the design to the page and new picker. In [static/style.css](D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/static/style.css), use the design’s colors, type, spacing, message styles, button and focus states. Set the phone layout breakpoint to under 600px and keep the controls from scrolling sideways.
- Turns: 1 · New chat: yes
- I checked: ran python -m pytest and all 12 passed, confirmed page loads at http://127.0.0.1:8000/. Inspected the page at desktop and phone widths, and tabbed through the controls successfully.
- Next time: I will check that I can tab through controlls earlier on

## 2026-12-05 - Write Acceptance Test
- Branch: addon
- First prompt: Write the acceptance tests first. Add rows to [docs/test-plan.md](D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/docs/test-plan.md) for the explanation-level control, its choices and default, and New chat’s reset behavior. In [tests/test_main.py](D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/tests/test_main.py), extend the homepage test to check that the control and its three options are served.
- Turns: 1 · New chat: yes
- I checked: Ran the focused homepage test and confirmed it fails because the control is not in the current page yet.
- Next time: I will read over changes to better understand

## 2026-12-05 - Add the Explanation-Level Picker
- Branch: addon
- First prompt: Add the explanation-level picker. In [static/index.html](D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/static/index.html), add a labeled select with Beginner, Intermediate, and Advanced options; select Intermediate by default.  In static/style.css, match the explanation-level picker's style to match the model picker.  Keep the model picker and existing message controls.
- Turns: 1 · New chat: yes
- I checked: checked that the labeled explanation-level picker with Beginner, Intermediate, and Advanced options were added and styled to match the model picker. The focused homepage test and full pytest suite passed (12 tests).
- Next time: I will read over my checks first because the agent made a change to it that I didn't ask it to. I should add to my rules for the agent not to make changes to the plan without me asking it to.

## 2026-12-5 - Send the Selected Level with Each Chat Request
- Branch: addon
- First prompt: Send the selected level with each chat request. In [static/app.js](D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/static/app.js), map each level to a clear instruction for the model and include that instruction as a system message before the conversation history in each /chat request. Use Intermediate when the selection is empty or invalid. Keep the user’s conversation history in the browser. Tests to add: In tests/test_main.py, add a focused test confirming /chat accepts and forwards a system message to the mocked Ollama call.
- Turns: 1 · New chat: yes
- I checked: Passed 13 tests. Used the browser to send one message at each level and inspected the replies. Confirmed the selected model and prior conversation messages are still sent.  Sent a message with an empty or invalid selection to verify that an Intermediate response was received.
- Next time: I will do more tests and revisions on the selected levels

## 2026-12-5 - Reset the Level with Each New Chat
- Branch: addon
- First prompt: Reset the level when starting a new chat. Update static/app.js so New chat clears the displayed and sent history and returns the explanation picker to Intermediate.
Tests to add: Add the New chat reset case to the browser acceptance checks in docs/test-plan.md; the existing Python tests do not exercise browser interactions.
- Turns: 1 · New chat: yes
- I checked: All 13 tests passed. I chose another level, sent a message, then selected New chat. Confirmed the conversation was empty, Intermediate was selected, and follow-up request contains no earlier conversation messages.
- Next time: I should refresh my browser before testing

## 2026-12-5 - Check Message Rendering and Request States
- Branch: addon
- First prompt: Check message rendering and request states. Preserve textContent rendering, Enter-to-send, Shift+Enter for a newline, and the existing busy and error handling in static/app.js. Add or clarify the corresponding browser acceptance cases in docs/test-plan.md.
- Turns: 1 · New chat: yes
- I checked: Passed all 13 tests. Sent text containing <i>hi</i> and confirmed it displayed literally; confirmed Send is disabled while waiting; stop Ollama, confirmed a readable error appears without adding the failed message, then restart Ollama, confirmed sending works.
- Next time: I should review changes carefully to better understand

## 2026 -12 -5 - Run the Full Regression and Acceptance Checks
- Branch: addon
- First prompt: Run the full regression and acceptance checks. Keep [main.py](D:/Docs/Kat Docs/Education/SCC/SCC-GIT/CIS282/agentic-ai/chat-web/main.py) unchanged; it already serves the page and static files, supports conversation history, and accepts system messages. Run python -m pytest from chat-web, then walk through the add-on’s browser acceptance cases.
- Turns: 1 · New chat: yes
- I checked: Passed all 13 tests. Confirmed existing /health, /echo, /models, and /chat tests still pass, and verified the browser cases for model loading, all three levels, recall within a conversation, reset, plain-text rendering, busy state, and Ollama errors.
- Next time: I should review all changes that were made in building this feature