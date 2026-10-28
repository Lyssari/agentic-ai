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