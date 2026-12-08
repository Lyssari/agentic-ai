# AGENTS.md — chat-web

## Purpose
This program measures the length of a message that the user provides and returns the message along with the character length of the input and says what Ollama models are installed and returns their names.

## Stack
Python 3, FastAPI, uvicorn.

## Structure
- main.py: the FastAPI app and all routes are still there
- static/: the chat page (index.html, style.css, app.js) are included
- docs/: specs, plans, the session log, the evidence is there

## Conventions
- The page is plain HTML, CSS, and JavaScript in static/. No frameworks, no build step, and nothing will be loaded from other websites.
- Show text from users or the model with textContent, never use innerHTML.
- One task done per chat.  If a plan file exists, use the plan for the source of what's done and what's next.

## How to run
Activate the venv, then: uvicorn main:app --reload
Test bench: http://127.0.0.1:8000/docs

## Testing
- Tests live in tests/ and run with: python -m pytest (from the chat-web folder).
- Tests never call the real Ollama. Fake every call main.py makes to Ollama.
- Each test checks one behavior from docs/test-plan.md and checks the response body, not just the status code.
- Never edit or delete a test to make it pass. Fix the code, or stop and tell me why you think the test is wrong.
- Don't add, remove, or change packages in requirements.txt unless I ask.

## Rules
- Never put API keys, passwords, or tokens in any file.
- Don't add a dependency without asking me first.
- Keep changes small: one feature per request.
- Explain every change in plain language when you finish.
- Verify that changes or additions work correctly before marking a task complete.
- Verify that existing routes continue working when adding new functionality.
- Read AGENTS.md and any referenced project documentation before making code changes.
- Do not modify docs/addon-plan.md unless I explicitly ask. 

## Design
- Follow docs/design.md for every style change. Use its CSS variables; don't invent new colors or sizes.
- Every new control has visible hover, focus, and disabled states.

## Done means
- Application has been tested in /docs 
- The application runs without errors
- The expected output is returned 
- Code changes are documented
- python -m pytest passes.