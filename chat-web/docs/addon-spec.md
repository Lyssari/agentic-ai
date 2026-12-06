# addon Spec: the explanation level (Beginner, Intermediate, Advanced)

## Goal
A person using the chat application can select an Explanation Level (Beginner, Intermediate, Advanced), send a message, and view responses that coorespond to their chosen difficulty level.  The user should be able to have a conversation with chat history and start a new conversation under a different explanation level when desired.

## What the user can do
- Open http://127.0.0.1:8000/ and see the chat page.
- Pick a model from a list of installed models (from GET /models).
- Pick an explanation level for Beginner, Intermediate, or Advanced.
- Type a message and send it with the Send button or the Enter key (Shift+Enter makes a new line).
- See their message, then the model's reply which the response reflects their chosen explanation level of difficulty in either Beginner, Intermediate or an Advanced level of difficulty to understand.
- Keep chatting: the page remembers the conversation and sends the whole history to POST /chat each time.
- Start over with a New chat button that clears the conversation.
- Start over with the default of Intermediate or if chosen, a different explanation level of difficulty that gives responses that are beginner level, intermediate level or advanced level depending on the user's choice.

## Behavior details
- While waiting for a reply, the Send button is disabled and the page shows that it's working.
- If /chat returns an error (for example 503 when Ollama is quit), show the error's message on the page in plain words. The failed message is not added to the conversation.
- All message text is shown as plain text: a message like <i>hi</i> appears with the tags visible.
- When an explanation level of Beginner is chosen, the response will use simple language, avoid technical jargon when possible and use easily understood responses similar to that of a 5th grader with simple examples.
- When an explanation level of Intermediate is chosen, the response will include moderate detail as if the user has some familiarity to the topic, it should have some technical concepts easily understood within the field of interest.
- When an explanation level of Advanced is chosen, the response will provide detailed and technical explanations that reflect what someone deep in the field would understand.
- When no explanation level is chosen, the response will default to intermediate.

## Constraints
- Files: static/index.html, static/style.css, static/app.js. Serve the page at GET / and the files under /static.
- Plain HTML, CSS, and JavaScript. No frameworks, no build step, nothing loaded from other websites.
- No new Python dependencies. Don't change /health, /echo, /models, or /chat.
- The conversation lives in the browser (a JavaScript list). The server still stores nothing.
- Page must work without requiring the browser to refresh when starting a new chat.
- addon feature must work without affecting prior features. Don't change model drop down, send box or new chat options.

## Out of scope
Keeping conversations after a page reload, streaming replies, user accounts, styling beyond clean and readable.

## Done when
- Opening http://127.0.0.1:8000/ shows the chat page
- installed models show in the model list
- the explanation levels of Beginner, Intermediate and Advanced show in the explanation list.
- POST /chat includes the selected explanation level in the request body
- POST /chat with level "beginner" sends Ollama a system message with the beginner instructions
- POST /chat with level "Intermediate" sends Ollama a system message with the intermediate instructions
- POST /chat with level "Advanced" sends Ollama a system message with the advanced instructions
- when typing a message and pressing enter, the message appears with a reply that cooresponds to the chosen explanation level of Beginner, Intermediate or Advanced.
- when sending information then asking to recall that information the reply knows
- when selecting new chat, the conversation clears and asking for earlier information it can't recall that information anymore
- when selecting new chat, the explanation level defaults back to Intermediate level.
- text stays text, it displays tags that are typed it doesn't format text from what is in the tags
- it is busy while a reply is coming which makes send disabled or the page shows it's working and you can't double-send
- when quiting Ollama and sending a message, a readable error appears and nothing crashes. When Restarting Ollama it works.