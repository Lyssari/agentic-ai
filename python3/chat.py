import requests

MODEL = "llama3.2:3b"
URL = "http://localhost:11434/api/chat"


def ask(history):
    """Send the conversation history and return the reply text and token count."""
    response = requests.post(URL, json={"model": MODEL, "messages": history, "stream": False})
    data = response.json()
    return data["message"]["content"], data.get("prompt_eval_count", 0)


def main():
    history = []
    prompts = [
        "My name is Kathleen and my favorite language is Python. Remember that.",
        "In one sentence, what is a virtual environment?",
        "What is my name and my favorite language?"
    ] 

    try:
        for turn, prompt in enumerate(prompts, start=1):
            history.append({"role": "user", "content": prompt})
            reply, tokens = ask(history)
            history.append({"role": "assistant", "content": reply})
            print(f"--- turn {turn} ---")
            print(f"model: {reply.strip()}")
            print(f"[{len(history)} messages; {tokens} tokens sent]")

    except requests.ConnectionError:
        print("Could not connect to Ollama.  Make sure Ollama is running.")

    # the token number climbs after each turn because it is cumulative; it adds onto turn one on turn two and on turn three it counts one, two & three/
    # each token count includes all previous turns
    
if __name__ == "__main__":
    main()