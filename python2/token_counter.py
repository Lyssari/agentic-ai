"""token_counter.py — Python II assignment.

Three functions above main(), then a main() that uses them.
Run from the folder that contains sample.txt, hello.py, and token_tally.py.
"""

FILES = ["sample.txt", "hello.py", "token_tally.py"]


def estimate_tokens(words):
    """Rough token estimate: 3 words is about 4 tokens."""
    # TODO: Part A
    return words * 4 // 3


def file_stats(path):
    """Return (lines, words, chars) for the file at path."""
    # TODO: Part B — open with `with`, read, return three values
    with open(path, "r", encoding="utf-8") as file:
        text = file.read()
    return len(text.splitlines()), len(text.split()), len(text)

def word_counts(path):
    """Return a dict of word -> how many times it appears in the file."""
    # TODO: Part C — read line by line, clean each word, count with a dict
    counts = {}
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            for word in line.split():
                word = word.lower().strip(".,;:!?\"'()")

                if word:
                    counts[word] = counts.get(word, 0) + 1
    return(counts)

def main():
    # TODO: Part B — the report table (loop over FILES) with a TOTAL row

    total_tokens = 0
    with open("report.txt", "w", encoding="utf-8") as f:                              # STRETCH GOAL
        f.write(f"{'file':<16} {'lines':>6} {'words':>6} {'chars':>6} {'tokens':>7}") # STRETCH GOAL
    print(f"{'file':<16} {'lines':>6} {'words':>6} {'chars':>6} {'tokens':>7}")
    for file in FILES:
        lines, words, chars = (file_stats(file))
        tokens = estimate_tokens(words)
        total_tokens += tokens
        print(f"{file:<16} {lines:>6} {words:>6} {chars:>6} {tokens:>7}")
        with open("report.txt", "a", encoding="utf-8") as f:                           # STRETCH GOAL
            f.write(f"\n{file:<16} {lines:>6} {words:>6} {chars:>6} {tokens:>7}")      # STRETCH GOAL

    print(f"{'TOTAL':<16} {'':>6} {'':>6} {'':>6} {total_tokens:>7}")
    with open("report.txt", "a", encoding="utf-8") as f:                               # STRETCH GOAL
        f.write(f"\n{'TOTAL':<16} {'':>6} {'':>6} {'':>6} {total_tokens:>7}")          # STRETCH GOAL 

    print()

    # TODO: Part C — words in sample.txt that appear more than once, alphabetical
    counts = word_counts("sample.txt")

    repeated_words = []

    for word, count in counts.items():
        if count > 1:
            repeated_words.append((word, count))

    repeated_words.sort()

    print("most common words in sample.txt")

    for word, count in repeated_words:
        print(f"{word:<12} {count}")

    print()
    print(f"{len(counts)} different words; {len(repeated_words)} of them appear more than once")


if __name__ == "__main__":
    main()