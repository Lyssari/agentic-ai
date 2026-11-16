# Test plan

| # | Behavior (from my specs) | What it checks (my words) | Test name |
|---|---|---|---|
| 1 | GET /health returns {"status": "ok"} | confirmation of "ok" is displayed when the application is running correctly | |
| 2 | POST /echo returns the message and its length | the message is displayed along with how many characters it has for length | |
| 3 | POST /echo with no message is 422 | error 422 is displayed if no message is inputed | |
| 4 | GET /models lists installed model names | dropdown menu includes the installed models | |
| 5 | GET /models is 503 when Ollama is down | if Ollama isn't running, error 503 is displayed | |
| 6 | POST /chat returns the reply and the model used | the message is displayed along with the model's response and what model was used for the response | |
| 7 | POST /chat sends the whole history to Ollama, with "stream": false | previous messages are displayed and kept in chat history as a whole conversation so the model can remember previous messages in the conversation not just the last message | |
| 8 | POST /chat uses the model I pick | confirms the selected model is used to generate a response | |
| 9 | POST /chat with an empty history is 422 | error 422 is displayed if no message is in history | |
| 10 | POST /chat is 502 with Ollama's message when Ollama answers with an error | errors are displayed when Ollama has an error | |
| 11 | POST /chat is 503 when Ollama is down | if ollama isn't running, message displays letting the person know to check Ollama | |
| 12 | GET / serves the chat page with its controls | the chat interface loads correctly with all the features | |