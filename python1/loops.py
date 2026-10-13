def main():
    for i in range(3):
        print(i, end=" ")
    print()
    for i in range(10, 0, -3):
        print(i, end=" ")
    print()
    
    print()

    # enumerate gives you the position and the value together
    for i, word in enumerate(["tokens", "cost", "budget"], start=1):
        print(i, word)

    print()

    # a conversation where every turn re-sends the whole history
    history = 0
    for turn in range(1, 6):
        sent = history + 200
        print(f"turn {turn}: sending {sent:>5,} tokens")
        history += 200 + 400

    print()

    # while loop with a safety valve
    spent = 0.0
    turn = 0
    while spent < 0.05:
        turn += 1 # there is no ++ in Python
        spent += 0.012
        if turn > 100:
            break
    print(f"budget hit after {turn} turns")

if __name__ == "__main__":
    main()