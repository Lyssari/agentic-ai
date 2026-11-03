import json
from http.client import HTTPException as HTTPProtocolError
from typing import Literal
from urllib.error import URLError
from urllib.request import urlopen

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class EchoRequest(BaseModel):
    message: str


class ChatMessage(BaseModel):
    role: Literal["user", "assistant", "system"]
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1)
    model: str = "llama3.2:3b"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/models")
def models():
    try:
        with urlopen("http://localhost:11434/api/tags", timeout=3) as response:
            tags = json.load(response)
        model_names = [model["name"] for model in tags["models"]]
        if not all(isinstance(name, str) for name in model_names):
            raise ValueError("Ollama returned an invalid model name")
    except (
        URLError,
        HTTPProtocolError,
        TimeoutError,
        OSError,
        ValueError,
        KeyError,
        TypeError,
    ):
        raise HTTPException(
            status_code=503,
            detail="Can't reach Ollama. Is it running?",
        )

    return {"models": model_names}


@app.post("/echo")
def echo(request: EchoRequest):
    return {"message": request.message, "length": len(request.message)}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": request.model,
                "messages": [message.dict() for message in request.messages],
                "stream": False,
            },
            timeout=120,
        )
    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Can't reach Ollama. Is it running?",
        )

    try:
        ollama_response = response.json()
    except ValueError:
        ollama_response = {}

    if not response.ok:
        error = ollama_response.get("error", response.text)
        raise HTTPException(status_code=502, detail=f"Ollama error: {error}")

    try:
        reply = ollama_response["message"]["content"]
        model = ollama_response.get("model", request.model)
    except (KeyError, TypeError):
        raise HTTPException(status_code=502, detail="Ollama returned an invalid response")

    return {"reply": reply, "model": model}
