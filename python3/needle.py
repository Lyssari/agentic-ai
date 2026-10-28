import requests

MODEL = "llama3.2:3b"
URL = "http://localhost:11434/api/generate"
NEEDLE = "The maintenance code is ZEBRA-42."
SIZES = [200, 800, 2000, 5000, 10000]


def build_prompt(filler_words):
    """prompt with the needle at the start, filler in the middle and question at the end"""
    sentence = "The quarterly report was filed on time and contained no surprises. "
    filler = " ".join((sentence * (filler_words // 11 + 1)).split()[:filler_words])
    return (f"IMPORTANT FACT: {NEEDLE}\n\n{filler}\n\n"
            f"Question: What was the IMPORTANT FACT stated at the very beginning? "
            f"Answer with the fact only.")


def ask(prompt):
    """Send a prompt to the model and return the answer text and token count."""
    # added options that increased num_ctx to 16384 for a larger context window / all are True now for up to 10,000 filler words
    response = requests.post(URL, json={"model": MODEL, "prompt": prompt, "stream": False, "options": {"num_ctx": 16384}})
    data = response.json()
    return data["response"], data.get("prompt_eval_count", 0)


def main():
    for size in SIZES:
        answer, tokens = ask(build_prompt(size))
        found = "ZEBRA-42" in answer
        print(f"{size:>6,} filler words  {tokens:>6,} tokens  recalled: {found}")
        if not found:
            print(f"recall failed at {size:,} filler words (~{tokens:,} tokens)")
            break


if __name__ == "__main__":
    main()