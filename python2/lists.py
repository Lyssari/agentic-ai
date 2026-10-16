def main():

    # Part 1 - Lists (1A)
    files = ["sample.txt", "hello.py"]
    files.append("token_tally.py")
    print(files, len(files))
    print(files[0], files[-1], files[1:])
    print("hello.py" in files)
    files[0] = "notes.txt"
    print(files)

    # Loop over it (1B)
    print()
    for path in files:
        print(path)
    nums = [4, 1, 3]
    print(sum(nums), min(nums), max(nums))
    print(sorted(nums), nums)
    nums.sort()
    print(nums)

    # The Trap (1C) - When b = a you get [1, 2, 3] but When b = a.copy() you get a copy for just [1, 2]
    print()
    a = [1, 2]
    b = a.copy()
    b.append(3)
    print(a)



if __name__ == "__main__":
    main()