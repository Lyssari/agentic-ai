## Page Plan

- [x] Step 1: Confirm page serving and existing routes. Check that / serves the page and /static serves its assets. If the root page route is not already configured, add page serving in main.py without changing /health, /echo, /models, or /chat.
Files: main.py only if needed; otherwise no change
Check: Open http://127.0.0.1:8000/ and confirm the page loads. Open /docs and confirm /health, /echo, /models, and /chat are still listed.

- [x] Step 2: Create the page structure. Add the model selector, conversation area, message input, Send button, New chat button, and status/error area.
Files: static/index.html
Check: Open / and confirm the page controls and conversation area appear.

- [x] Step 3: Make the page readable and usable. Style the layout and controls for a clean, readable chat page.
Files: static/style.css
Check: Reload / and confirm the controls and message area are easy to see and use.

- [x] Step 4: Load the installed models. Fetch the model list from GET /models and fill the model selector.
Files: static/app.js
Check: Open the selector and confirm it lists the installed models.

- [x] Step 5: Display messages as plain text. Add browser-side conversation state and render user and model messages using textContent rather than innerHTML.
Files: static/app.js, static/style.css
Check: Display a message containing <i>hi</i> and confirm the tags appear literally instead of formatting the text.

- [x] Step 6: Send a message and show the reply. Connect the Send button to POST /chat, using the request and response format supported by the existing route. Show the user message and model reply in the conversation.
Files: static/app.js
Check: Send a message and confirm both it and the reply appear.

- [x] Step 7: Continue the conversation with history. Keep the conversation in a JavaScript list and send the full history with each /chat request.
Files: static/app.js
Check: Share a piece of information, ask about it in a follow-up, and confirm the model can use the earlier message.

- [x] Step 8: Support keyboard sending and busy feedback. Send on Enter, use Shift+Enter for a newline, and disable Send while a reply is pending while showing a working status.
Files: static/app.js, static/index.html, static/style.css
Check: Try both Enter shortcuts, then send a message and confirm the page shows that it’s working and prevents another send until the reply arrives.

- [x] Step 9: Add New chat behavior. Clear the browser-side history and conversation display without refreshing the page.
Files: static/app.js
Check: Start a new chat and ask about information from the previous conversation; confirm that prior history is no longer sent.

- [x] Step 10: Handle request failures. Show a readable error when /chat fails, and ensure a failed message is not added to conversation history.
Files: static/app.js
Check: Stop Ollama, send a message, and confirm the page shows an error without crashing. Confirm the failed message was not added to the conversation history. Restart Ollama and confirm sending works again.

- [x] Step 11: Run a final verification of the page and routes. Files: no changes expected
Check: Open the page at /, try the documented flows, and confirm the existing routes still work in /docs.



## Review Notes

1. Added a check at the beginning to confirm page servers exisiting routes first because features depend on this.

2. Specified not to use innerHTML in step 5 for clarification and to avoid rendering HTML.

3. For step 10, added that failed message shouldn't be added to the conversation history.  The original plan only verified that an error was displayed when a request failed.  Without this check, messages from failed requests could remain in chat history.  I wanted to verify both error handling and the conversation history didn't include failed messages.

4. Made step 11 a final verification step to ensure my page and routes still work
