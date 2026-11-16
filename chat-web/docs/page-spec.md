# Spec: the chat page

## Goal
A person using the chat application can select a model, send a message, and view responses.  They should be able to have a conversation with chat history and start a new conversation when desired.

## What the user can do
- Open http://127.0.0.1:8000/ and see the chat page.
- Pick a model from a list of installed models (from GET /models).
- Type a message and send it with the Send button or the Enter key (Shift+Enter makes a new line).
- See their message, then the model's reply.
- Keep chatting: the page remembers the conversation and sends the whole history to POST /chat each time.
- Start over with a New chat button that clears the conversation.

## Behavior details
- While waiting for a reply, the Send button is disabled and the page shows that it's working.
- If /chat returns an error (for example 503 when Ollama is quit), show the error's message on the page in plain words. The failed message is not added to the conversation.
- All message text is shown as plain text: a message like <i>hi</i> appears with the tags visible.

## Constraints
- Files: static/index.html, static/style.css, static/app.js. Serve the page at GET / and the files under /static.
- Plain HTML, CSS, and JavaScript. No frameworks, no build step, nothing loaded from other websites.
- No new Python dependencies. Don't change /health, /echo, /models, or /chat.
- The conversation lives in the browser (a JavaScript list). The server still stores nothing.
- Page must work without requiring the browser to refresh when starting a new chat.

## Out of scope
Keeping conversations after a page reload, streaming replies, user accounts, styling beyond clean and readable.

## Done when
- Opening http://127.0.0.1:8000/ shows the chat page
- installed models show in the model list
- when typing a message and pressing enter, the message appears with a reply
- when sending information then asking to recall that information the reply knows
- when selecting new chat, the conversation clears and asking for earlier information it can't recall that information anymore
- text stays text, it displays tags that are typed it doesn't format text from what is in the tags
- it is busy while a reply is coming which makes send disabled or the page shows it's working and you can't double-send
- when quiting Ollama and sending a message, a readable error appears and nothing crashes. When Restarting Ollama it works.