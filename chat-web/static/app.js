const modelSelect = document.querySelector("#model-select");
const statusMessage = document.querySelector("#status");
const errorMessage = document.querySelector("#error");
const conversationElement = document.querySelector("#conversation");
const conversation = [];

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

renderConversation();
loadModels();
