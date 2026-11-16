import json
from http.client import HTTPException as HTTPProtocolError
from pathlib import Path
from typing import Literal
from urllib.error import URLError
from urllib.request import urlopen

import requests
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI()
STATIC_DIR = Path(__file__).parent / "static"

if STATIC_DIR.is_dir():
    app.mount(
        "/static",
        StaticFiles(directory=STATIC_DIR),
        name="static",
    )


@app.get("/", include_in_schema=False)
def page():
    index_file = STATIC_DIR / "index.html"
    if not index_file.is_file():
        raise HTTPException(status_code=404, detail="The page has not been created yet")
    return FileResponse(index_file)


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
    return {"message": request.message, "length": len(request.message) -1}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": request.model,
                "messages": [message.model_dump() for message in request.messages],
                "stream": False,
            },
            timeout=120,
        )
    except (requests.ConnectionError, requests.Timeout):
        raise HTTPException(
            status_code=503,
            detail="Can't reach Ollama. Is it running?",
        )

    try:
        result = response.json()
    except ValueError:
        result = {}

    if response.status_code >= 400 or (
        isinstance(result, dict) and "error" in result
    ):
        error = (
            result.get("error")
            if isinstance(result, dict)
            else None
        ) or response.text or "Unknown Ollama error"
        raise HTTPException(status_code=502, detail=f"Ollama error: {error}")

    try:
        if not isinstance(result, dict):
            raise TypeError
        reply = result["message"]["content"]
        model = result["model"]
        if not isinstance(reply, str) or not isinstance(model, str):
            raise TypeError
    except (KeyError, TypeError):
        raise HTTPException(status_code=502, detail="Ollama error: invalid response")

    return {"reply": reply, "model": model}
