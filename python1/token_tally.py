def main():
    # ============================================================
    # PART A — words to tokens
    # ============================================================
    print("PART A — words to tokens")
    # TODO: print a header row with two right-aligned columns: words, tokens
    # TODO: loop over the word counts 100, 200, 300 ... 1000
    #         compute the tokens for that many words
    #         print one row: words and tokens, right-aligned, with commas
    print(f"{'words':>8}{'tokens':>8}")

    words = 100
    tokens = words * 4 // 3

    print(f"{words:>8}{tokens:>8}")

    for words in range(100, 1001, 100):
        tokens = words * 4 // 3
        print(f"{words:>8}{tokens:>8}")


    # ============================================================
    # PART B — the tier
    # ============================================================
    print("\nPART B — the tier")
    tier = "small"
    # TODO: if the tier is "small", set speed to "fastest" and limit to 4000
    #       if it is "mid",        set speed to "balanced" and limit to 32000
    #       if it is "flagship",   set speed to "slowest" and limit to 128000
    #       otherwise, print "Unknown tier: <the tier>" and return

    # TODO: print three labeled lines: tier (in capitals), speed, limit (with a comma)

    if tier == "small":
        speed, limit = "fastest", 4000
    elif tier == "mid":
        speed, limit = "balanced", 32000
    elif tier == "flagship":
        speed, limit = "slowest", 128000
    else:
        print(f"Unknown tier: {tier}")
        return

    print(f"tier\t: {tier.upper()}")
    print(f"speed\t: {speed}")
    print(f"limit\t: {limit:,} tokens per conversation")


    # ============================================================
    # PART C — a 10-turn conversation
    # ============================================================
    print("\nPART C — a 10-turn conversation")
    turns = 10
    user_tokens = 200
    reply_tokens = 400
    history = 0   # everything said so far — re-sent on every turn

    # TODO: print a header row: turn, sent
    # TODO: loop over turn numbers 1 through 10, and for each turn:
    #         1. sent = the history so far + this turn's user_tokens
    #         2. print the turn number and sent, right-aligned
    #            (if sent is over the limit, add "  <-- over the limit" to the line)
    #         3. add this turn's user_tokens AND reply_tokens to the history
    #            <-- write a one-line comment here saying why this comes last

    # TODO: after the loop, print two lines:
    #         "Turn 1 sent ___ tokens. Turn 10 sent ___ tokens."
    #         "Same message size every time — the history is what grew."

    # Context window
    # deal with compounding conversation
    print(f"{'turn\t'}{'sent':>6}")

    for turn in range(1, 11):
        sent = history + 200

        if sent > limit:
            print (f"{turn:>4}\t {sent:>5,}\t<-- over the limit")
        else:
            print (f"{turn:>4}\t {sent:>5}")

        history += 200 + 400 # user message/question + AI response/reply

    print()

    print(f"Turn 1 sent 200 tokens. Turn 10 sent 5,600 tokens.")
    print(f"Same message size every time — the history is what grew.")


    # ============================================================
    # Stretch Goal 
    # ============================================================
    print("\nPART Stretch Goal — optional, +5 points")
    turns = 10
    user_tokens = 200
    reply_tokens = 400
    history = 0   # everything said so far — re-sent on every turn
    limit = 4000

    print(f"{'turn\t'}{'sent':>6}")

    for turn in range(1, 11):
        sent = history + 200

        if sent > limit:
            print(f"conversation stopped at turn {turn}")
            break
        else:
            print (f"{turn:>4}\t {sent:>5}")

        history += 200 + 400 # user message/question + AI response/reply

    print()


if __name__ == "__main__":
    main()