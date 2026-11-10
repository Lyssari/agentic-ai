Create the page structure. Add the model selector, conversation area, message input, Send button, New chat button, and status/error area.
Files: static/index.html
Check: Open / and confirm the page controls and conversation area appear.

Make the page readable and usable. Style the layout and controls for a clean, readable chat page.
Files: static/style.css
Check: Reload / and confirm the controls and message area are easy to see and use.

Load the installed models. Fetch the model list from GET /models and fill the model selector.
Files: static/app.js
Check: Open the selector and confirm it lists the installed models.

Display messages as plain text. Add browser-side conversation state and render user and model messages using textContent.
Files: static/app.js, static/style.css
Check: Display a message containing <i>hi</i> and confirm the tags appear literally instead of formatting the text.

Send a message and show the reply. Connect the Send button to POST /chat, using the request and response format supported by the existing route. Show the user message and model reply in the conversation.
Files: static/app.js
Check: Send a message and confirm both it and the reply appear.

Continue the conversation with history. Keep the conversation in a JavaScript list and send the full history with each /chat request.
Files: static/app.js
Check: Share a piece of information, ask about it in a follow-up, and confirm the model can use the earlier message.

Support keyboard sending and busy feedback. Send on Enter, use Shift+Enter for a newline, and disable Send while a reply is pending while showing a working status.
Files: static/app.js, static/index.html, static/style.css
Check: Try both Enter shortcuts, then send a message and confirm the page shows that it’s working and prevents another send until the reply arrives.

Add New chat behavior. Clear the browser-side history and conversation display without refreshing the page.
Files: static/app.js
Check: Start a new chat and ask about information from the previous conversation; confirm that prior history is no longer sent.

Handle request failures. Show a readable error when /chat fails, and ensure a failed message is not added to conversation history.
Files: static/app.js
Check: Stop Ollama, send a message, and confirm the page shows an error without crashing. Restart Ollama and confirm sending works again.

Confirm page serving and existing routes. Check that / serves the page and /static serves its assets. If the root page route is not already configured, add page serving in main.py without changing /health, /echo, /models, or /chat.
Files: main.py only if needed; otherwise no change
Check: Open the page at /, try the documented flows, and confirm the existing routes still work in /docs.