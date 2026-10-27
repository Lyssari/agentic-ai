import requests

MODEL = "llama3.2:3b"
URL = "http://localhost:11434/api/chat"


def ask(history):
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
    for prompt in prompts:
        history.append({"role": "user", "content": prompt})
        reply, tokens = ask(history)
        history.append({"role": "assistant", "content": reply})
        print(f"model: {reply.strip()}")
        print(f"[{len(history)} messages; {tokens} tokens sent]")

    # the token number climbs after each turn because it is cumulative; it adds onto turn one on turn two and on turn three it counts one, two & three/
    # each token count includes all previous turns
    
if __name__ == "__main__":
    main()