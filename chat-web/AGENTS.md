# AGENTS.md — chat-web

## Purpose
This program measures the length of a message that the user provides and returns the message along with the character length of the input and says what Ollama models are installed and returns their names.

## Stack
Python 3, FastAPI, uvicorn.

## How to run
Activate the venv, then: uvicorn main:app --reload
Test bench: http://127.0.0.1:8000/docs

## Rules
- Never put API keys, passwords, or tokens in any file.
- Don't add a dependency without asking me first.
- Keep changes small: one feature per request.
- Explain every change in plain language when you finish.
- Verify that changes or additions work correctly before marking a task complete.
- Verify that existing routes continue working when adding new functionality.
- Read AGENTS.md and any referenced project documentation before making code changes.

## Done means
- Application has been tested in /docs 
- The application runs without errors
- The expected output is returned 
- Code changes are documented