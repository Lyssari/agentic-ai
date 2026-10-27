import requests


def main():
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
    except requests.ConnectionError:
        print("Can't reach Ollama - is it running?")
        return
    print(response.status_code)
    data = response.json()
    print(data["models"][0]["name"])

    body = {"model": "llama3.2:3b", "prompt": "Explain a foreign key in one sentence.", "stream": False}
    response = requests.post("http://localhost:11434/api/generate", json=body)
    data = response.json()
    print(data["response"])
    print(data.get("prompt_eval_count", 0), "tokens in,", data.get("eval_count", 0), "tokens out")


if __name__ == "__main__":
    main()