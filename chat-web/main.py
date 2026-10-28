import json
from http.client import HTTPException as HTTPProtocolError
from urllib.error import URLError
from urllib.request import urlopen

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class EchoRequest(BaseModel):
    message: str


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
