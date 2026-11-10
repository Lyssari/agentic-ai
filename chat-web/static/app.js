const modelSelect = document.querySelector("#model-select");
const statusMessage = document.querySelector("#status");
const errorMessage = document.querySelector("#error");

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

loadModels();
