import json
from io import BytesIO
from urllib.error import URLError

import pytest
import requests
from fastapi.testclient import TestClient

import main


@pytest.fixture
def client():
    return TestClient(main.app)


class FakeOllamaResponse:
    def __init__(self, body, status_code=200, text=""):
        self.body = body
        self.status_code = status_code
        self.text = text

    def json(self):
        return self.body


def test_health_returns_ok_status(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_echo_returns_message_and_character_length(client):
    response = client.post("/echo", json={"message": "hello"})

    assert response.status_code == 200
    assert response.json() == {"message": "hello", "length": 5}


def test_echo_without_message_returns_validation_error(client):
    response = client.post("/echo", json={})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "message"]
    assert response.json()["detail"][0]["type"] == "missing"


def test_models_returns_installed_model_names(client, monkeypatch):
    tags = {"models": [{"name": "llama3.2:3b"}, {"name": "qwen2.5:7b"}]}
    monkeypatch.setattr(
        main,
        "urlopen",
        lambda url, timeout: BytesIO(json.dumps(tags).encode("utf-8")),
    )

    response = client.get("/models")

    assert response.status_code == 200
    assert response.json() == {"models": ["llama3.2:3b", "qwen2.5:7b"]}


def test_models_returns_503_when_ollama_is_down(client, monkeypatch):
    def ollama_is_down(url, timeout):
        raise URLError("connection refused")

    monkeypatch.setattr(main, "urlopen", ollama_is_down)

    response = client.get("/models")

    assert response.status_code == 503
    assert response.json() == {"detail": "Can't reach Ollama. Is it running?"}


def test_chat_returns_reply_and_model(client, monkeypatch):
    monkeypatch.setattr(
        main.requests,
        "post",
        lambda *args, **kwargs: FakeOllamaResponse(
            {"model": "llama3.2:3b", "message": {"content": "Hello!"}}
        ),
    )

    response = client.post(
        "/chat",
        json={"messages": [{"role": "user", "content": "Hi"}]},
    )

    assert response.status_code == 200
    assert response.json() == {"reply": "Hello!", "model": "llama3.2:3b"}


def test_chat_sends_full_history_and_disables_streaming(client, monkeypatch):
    history = [
        {"role": "user", "content": "My name is Ada."},
        {"role": "assistant", "content": "Nice to meet you, Ada."},
        {"role": "user", "content": "What is my name?"},
    ]
    captured = {}

    def fake_post(url, json, timeout):
        captured["url"] = url
        captured["json"] = json
        captured["timeout"] = timeout
        return FakeOllamaResponse(
            {"model": "llama3.2:3b", "message": {"content": "Ada."}}
        )

    monkeypatch.setattr(main.requests, "post", fake_post)

    response = client.post("/chat", json={"messages": history})

    assert response.status_code == 200
    assert response.json() == {"reply": "Ada.", "model": "llama3.2:3b"}
    assert captured["url"] == "http://localhost:11434/api/chat"
    assert captured["json"]["messages"] == history
    assert captured["json"]["stream"] is False


def test_chat_accepts_and_forwards_system_message(client, monkeypatch):
    system_message = {
        "role": "system",
        "content": "Explain the answer in simple language.",
    }
    history = [system_message, {"role": "user", "content": "What is a loop?"}]
    captured = {}

    def fake_post(url, json, timeout):
        captured["json"] = json
        return FakeOllamaResponse(
            {"model": "llama3.2:3b", "message": {"content": "A repeated action."}}
        )

    monkeypatch.setattr(main.requests, "post", fake_post)

    response = client.post("/chat", json={"messages": history})

    assert response.status_code == 200
    assert response.json() == {
        "reply": "A repeated action.",
        "model": "llama3.2:3b",
    }
    assert captured["json"]["messages"] == history


def test_chat_uses_selected_model(client, monkeypatch):
    captured = {}

    def fake_post(url, json, timeout):
        captured["json"] = json
        return FakeOllamaResponse(
            {"model": "qwen2.5:7b", "message": {"content": "Hello!"}}
        )

    monkeypatch.setattr(main.requests, "post", fake_post)

    response = client.post(
        "/chat",
        json={
            "messages": [{"role": "user", "content": "Hi"}],
            "model": "qwen2.5:7b",
        },
    )

    assert response.status_code == 200
    assert response.json() == {"reply": "Hello!", "model": "qwen2.5:7b"}
    assert captured["json"]["model"] == "qwen2.5:7b"


def test_chat_with_empty_history_returns_validation_error(client):
    response = client.post("/chat", json={"messages": []})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "messages"]
    assert response.json()["detail"][0]["type"] == "too_short"


def test_chat_returns_502_with_ollama_error_message(client, monkeypatch):
    ollama_error = "model 'missing:latest' not found"
    monkeypatch.setattr(
        main.requests,
        "post",
        lambda *args, **kwargs: FakeOllamaResponse(
            {"error": ollama_error},
            status_code=404,
            text=json.dumps({"error": ollama_error}),
        ),
    )

    response = client.post(
        "/chat",
        json={"messages": [{"role": "user", "content": "Hi"}]},
    )

    assert response.status_code == 502
    assert response.json() == {"detail": f"Ollama error: {ollama_error}"}


def test_chat_returns_503_when_ollama_is_down(client, monkeypatch):
    def ollama_is_down(*args, **kwargs):
        raise requests.ConnectionError("connection refused")

    monkeypatch.setattr(main.requests, "post", ollama_is_down)

    response = client.post(
        "/chat",
        json={"messages": [{"role": "user", "content": "Hi"}]},
    )

    assert response.status_code == 503
    assert response.json() == {"detail": "Can't reach Ollama. Is it running?"}


def test_homepage_serves_chat_page_and_controls(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Ollama Chat" in response.text
    assert 'id="model-select"' in response.text
    assert '<label for="explanation-level-select">Explanation level</label>' in response.text
    assert '<select id="explanation-level-select"' in response.text
    assert '<option value="beginner">Beginner</option>' in response.text
    assert '<option value="intermediate" selected>Intermediate</option>' in response.text
    assert '<option value="advanced">Advanced</option>' in response.text
    assert 'id="conversation"' in response.text
    assert 'id="message-input"' in response.text
    assert 'id="send-button"' in response.text
    assert 'id="new-chat-button"' in response.text
    assert 'id="status"' in response.text
    assert 'id="error"' in response.text

def test_homepage_includes_explanation_level_control(client):
    response = client.get("/")

    assert response.status_code == 200
    assert 'id="explanation-level-select"' in response.text
    assert '<label for="explanation-level-select">Explanation level</label>' in response.text

def test_explanation_level_defaults_to_intermediate(client):
    response = client.get("/")

    assert response.status_code == 200
    assert '<option value="beginner">Beginner</option>' in response.text
    assert '<option value="intermediate" selected>Intermediate</option>' in response.text
    assert '<option value="advanced">Advanced</option>' in response.text    