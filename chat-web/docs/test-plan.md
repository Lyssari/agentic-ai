# Test plan

| # | Behavior (from my specs) | What it checks (my words) | Test name |
|---|---|---|---|
| 1 | GET /health returns {"status": "ok"} | confirmation of "ok" is displayed when the application is running correctly | test_health_returns_ok_status |
| 2 | POST /echo returns the message and its length | the message is displayed along with how many characters it has for length | test_echo_returns_message_and_character_length |
| 3 | POST /echo with no message is 422 | error 422 is displayed if no message is inputed | test_echo_without_message_returns_validation_error |
| 4 | GET /models lists installed model names | dropdown menu includes the installed models | test_models_returns_installed_model_names |
| 5 | GET /models is 503 when Ollama is down | if Ollama isn't running, error 503 is displayed | test_models_returns_503_when_ollama_is_down |
| 6 | POST /chat returns the reply and the model used | the message is displayed along with the model's response and what model was used for the response | test_chat_returns_reply_and_model |
| 7 | POST /chat sends the whole history to Ollama, with "stream": false | previous messages are displayed and kept in chat history as a whole conversation so the model can remember previous messages in the conversation not just the last message | test_chat_sends_full_history_and_disables_streaming |
| 8 | POST /chat uses the model I pick | confirms the selected model is used to generate a response | test_chat_uses_selected_model |
| 9 | POST /chat with an empty history is 422 | error 422 is displayed if no message is in history | test_chat_with_empty_history_returns_validation_error |
| 10 | POST /chat is 502 with Ollama's message when Ollama answers with an error | errors are displayed when Ollama has an error | test_chat_returns_502_with_ollama_error_message |
| 11 | POST /chat is 503 when Ollama is down | if ollama isn't running, message displays letting the person know to check Ollama | test_chat_returns_503_when_ollama_is_down |
| 12 | GET / serves the chat page with its controls | the chat interface loads correctly with all the features | test_homepage_serves_chat_page_and_controls |
| 13 | GET / serves the explanation-level control | the explanation level has a visible label and is available on the chat page | test_homepage_serves_chat_page_and_controls |
| 14 | Explanation-level control offers Beginner, Intermediate, and Advanced with Intermediate selected by default | all three explanation choices are available and Intermediate is initially selected | test_homepage_serves_chat_page_and_controls |
| 15 | New chat clears the conversation and resets the explanation level to Intermediate | after choosing another level and starting a new chat, the conversation is cleared, Intermediate is selected, and a follow-up request contains no earlier conversation messages | browser acceptance check |

## Browser acceptance checks

| Behavior | Steps | Expected result |
|---|---|---|
| New chat clears the conversation and resets the explanation level | Choose Advanced, send a message and wait for the reply, then select New chat. Send a follow-up message and inspect its `/chat` request payload. | The conversation display is empty after New chat, the explanation picker shows Intermediate, and the follow-up request has the Intermediate system instruction and only the follow-up user message, with no messages from the prior conversation. |

## Sabotage log

| What I broke | Test that failed | Restored? |
|---|---|---|
| /chat 503 changed to 500 | test_chat_returns_503_when_ollama_is_down | yes |
| /stream false changed to stream true | test_chat_sends_full_history_and_disables_streaming | yes |
| /health changed from "ok" to "okay" | test_health_returns_ok_status | yes |
