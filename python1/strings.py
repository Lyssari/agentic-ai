def main():
    s = "Agentic engineering isn't magic"
    print(len(s))
    print(s[0], s[-1])
    print(s[:7])
    print(s[8:])
    print(s.upper())
    print(s.split())
    print("magic" in s)
    print("-".join(["a", "b", "c"]))
    print("  padded  ".strip() + "|")

    print()

    print(s)

    print()

    text = "line one\nline two\nline three"
    for line in text.splitlines():
        print(f"{len(line):>3} chars ~ {len(line) / 4:.1f} tokens: {line}")

if __name__ == "__main__":
    main()