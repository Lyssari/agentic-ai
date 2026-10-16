def main():

    # Part 2 - Dictionaries (2A)
    limits = {"small": 4000, "mid": 32000}
    print(limits["mid"])
    limits["flagship"] = 128000
    print(limits)
    print("mid" in limits)
    print(limits.get("huge"))
    print(limits.get("huge", 0))

    # Looping and the counting idiom (2B)
    print()
    for tier, limit in limits.items():
        print(tier, limit)

    counts = {}
    for word in "the model the answer the end".split():
        counts[word] = counts.get(word, 0) + 1
    print(counts)


if __name__ == "__main__":
    main()