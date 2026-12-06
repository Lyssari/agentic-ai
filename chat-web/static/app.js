const modelSelect = document.querySelector("#model-select");
const explanationLevelSelect = document.querySelector("#explanation-level-select");
const messageInput = document.querySelector("#message-input");
const sendButton = document.querySelector("#send-button");
const newChatButton = document.querySelector("#new-chat-button");
const statusMessage = document.querySelector("#status");
const errorMessage = document.querySelector("#error");
const conversationElement = document.querySelector("#conversation");
const conversation = [];
let isSending = false;

const explanationInstructions = {
  beginner: "Explain the answer in simple, beginner-friendly language. Avoid jargon, define unfamiliar terms, and use clear examples.",
  intermediate: "Explain the answer with moderate detail for someone familiar with the topic. Clarify technical concepts and show how they fit together.",
  advanced: "Give a detailed, technically precise explanation for an expert. Include relevant nuance, assumptions, and specialized terminology.",
};

function renderConversation() {
  conversationElement.replaceChildren();

  for (const message of conversation) {
    const messageElement = document.createElement("article");
    messageElement.className = `message message--${message.role}`;

    const speaker = document.createElement("p");
    speaker.className = "message__speaker";
    speaker.textContent = message.role === "user" ? "You" : "Model";

    const content = document.createElement("p");
    content.className = "message__content";
    content.textContent = message.content;

    messageElement.append(speaker, content);
    conversationElement.append(messageElement);
  }
}

async function loadModels() {
  statusMessage.textContent = "Loading installed models…";
  errorMessage.hidden = true;
  errorMessage.textContent = "";

  try {
    const response = await fetch("/models");
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.detail || "Could not load installed models.");
    }

    if (!Array.isArray(result.models) || !result.models.every((model) => typeof model === "string")) {
      throw new Error("The model list was not in the expected format.");
    }

    for (const model of result.models) {
      const option = document.createElement("option");
      option.value = model;
      option.textContent = model;
      modelSelect.append(option);
    }

    if (result.models.length === 0) {
      statusMessage.textContent = "No installed models found.";
      return;
    }

    statusMessage.textContent = `Loaded ${result.models.length} installed model${result.models.length === 1 ? "" : "s"}.`;
  } catch (error) {
    statusMessage.textContent = "";
    errorMessage.textContent = error instanceof Error
      ? error.message
      : "Could not load installed models.";
    errorMessage.hidden = false;
  }
}

async function sendMessage() {
  if (isSending) {
    return;
  }

  const content = messageInput.value;
  const model = modelSelect.value;
  const requestedLevel = explanationLevelSelect.value;
  const instruction = Object.prototype.hasOwnProperty.call(
    explanationInstructions,
    requestedLevel,
  )
    ? explanationInstructions[requestedLevel]
    : explanationInstructions.intermediate;

  if (!content.trim()) {
    return;
  }

  errorMessage.hidden = true;
  errorMessage.textContent = "";

  if (!model) {
    errorMessage.textContent = "Choose a model before sending a message.";
    errorMessage.hidden = false;
    return;
  }

  isSending = true;
  sendButton.disabled = true;
  newChatButton.disabled = true;
  statusMessage.textContent = "Working...";

  try {
    let response;
    try {
      response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          messages: [
            { role: "system", content: instruction },
            ...conversation,
            { role: "user", content },
          ],
          model,
        }),
      });
    } catch {
      throw new Error("Could not reach the chat service. Check that the app and Ollama are running.");
    }

    let result;
    try {
      result = await response.json();
    } catch {
      result = null;
    }

    if (!response.ok) {
      const detail = typeof result?.detail === "string" ? result.detail : "";
      throw new Error(detail || `The chat request failed (HTTP ${response.status}).`);
    }

    if (!result || typeof result.reply !== "string" || typeof result.model !== "string") {
      throw new Error("The chat reply was not in the expected format.");
    }

    conversation.push(
      { role: "user", content },
      { role: "assistant", content: result.reply },
    );
    renderConversation();
    messageInput.value = "";
  } catch (error) {
    errorMessage.textContent = error instanceof Error && error.message
      ? error.message
      : "Could not send the message. Please try again.";
    errorMessage.hidden = false;
  } finally {
    isSending = false;
    sendButton.disabled = false;
    newChatButton.disabled = false;
    statusMessage.textContent = "Ready.";
  }
}

sendButton.addEventListener("click", sendMessage);
newChatButton.addEventListener("click", () => {
  conversation.length = 0;
  renderConversation();
  explanationLevelSelect.value = "intermediate";
});
messageInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    sendMessage();
  }
});
renderConversation();
loadModels();
