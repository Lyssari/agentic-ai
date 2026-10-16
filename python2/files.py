def main():
    # Part 4 - Files (4A)
    with open("sample.txt", encoding="utf-8") as f:
        text = f.read()
    print(len(text.splitlines()), len(text.split()), len(text))

    # Line by line, with line numbers (4B)
    print()
    with open("sample.txt", encoding="utf-8") as f:
        for n, line in enumerate(f, start=1):
            print(n, line)

    # Write a file, then read it back (4C)
    print()
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("report\n")
        f.write("done\n")
    with open("report.txt", encoding="utf-8") as f:
        print(f.read())

    # The safety net
    print()
    try:
        with open("nope.txt", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("no such file - check the folder you ran this from")


if __name__ == "__main__":
    main()