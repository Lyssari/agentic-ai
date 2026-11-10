const modelSelect = document.querySelector("#model-select");
const modelStatus = document.querySelector("#model-status");
const conversationElement = document.querySelector("#conversation");
const emptyState = document.querySelector("#empty-state");
const errorMessage = document.querySelector("#error-message");
const chatForm = document.querySelector("#chat-form");
const messageInput = document.querySelector("#message-input");
const sendButton = document.querySelector("#send-button");
const newChatButton = document.querySelector("#new-chat");

let conversation = [];
let isSending = false;

function showError(message) {
  errorMessage.textContent = message;
  errorMessage.hidden = false;
}

function clearError() {
  errorMessage.textContent = "";
  errorMessage.hidden = true;
}

function addMessage(role, content) {
  const message = document.createElement("article");
  message.className = `message message-${role}`;

  const label = document.createElement("span");
  label.className = "message-label";
  label.textContent = role === "user" ? "You" : "Assistant";

  const text = document.createElement("div");
  text.textContent = content;

  message.append(label, text);
  conversationElement.append(message);
}

function updateSendAvailability() {
  sendButton.disabled = isSending || !modelSelect.value;
  newChatButton.disabled = isSending;
  modelSelect.disabled = isSending || modelSelect.options.length <= 1;
  sendButton.textContent = isSending ? "Sending…" : "Send";
}

async function loadModels() {
  try {
    const response = await fetch("/models");
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Could not load installed models.");
    }
    if (!Array.isArray(data.models)) {
      throw new Error("The model list was not in the expected format.");
    }

    modelSelect.replaceChildren();
    for (const name of data.models) {
      const option = document.createElement("option");
      option.value = name;
      option.textContent = name;
      modelSelect.append(option);
    }

    if (data.models.length === 0) {
      const option = document.createElement("option");
      option.value = "";
      option.textContent = "No installed models found";
      modelSelect.append(option);
      modelStatus.textContent = "Install a model in Ollama, then reload this page.";
    } else {
      modelStatus.textContent = `${data.models.length} installed ${data.models.length === 1 ? "model" : "models"}`;
    }
  } catch (error) {
    modelSelect.replaceChildren();
    const option = document.createElement("option");
    option.value = "";
    option.textContent = "Models unavailable";
    modelSelect.append(option);
    modelStatus.textContent = error.message || "Could not load installed models.";
  }

  updateSendAvailability();
}

chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const messageText = messageInput.value.trim();
  if (!messageText || isSending || !modelSelect.value) {
    return;
  }

  clearError();
  isSending = true;
  updateSendAvailability();

  const nextConversation = [
    ...conversation,
    { role: "user", content: messageText },
  ];

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ messages: nextConversation, model: modelSelect.value }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "The message could not be sent.");
    }
    if (typeof data.reply !== "string") {
      throw new Error("The chat response was not in the expected format.");
    }

    emptyState.hidden = true;
    addMessage("user", messageText);
    addMessage("assistant", data.reply);
    conversation = [
      ...nextConversation,
      { role: "assistant", content: data.reply },
    ];
    messageInput.value = "";
    conversationElement.scrollTop = conversationElement.scrollHeight;
  } catch (error) {
    showError(error.message || "Could not reach the chat service. Please try again.");
  } finally {
    isSending = false;
    updateSendAvailability();
    messageInput.focus();
  }
});

messageInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
    event.preventDefault();
    chatForm.requestSubmit();
  }
});

newChatButton.addEventListener("click", () => {
  conversation = [];
  conversationElement.replaceChildren(emptyState);
  emptyState.hidden = false;
  messageInput.value = "";
  clearError();
  messageInput.focus();
});

modelSelect.addEventListener("change", clearError);

loadModels();
