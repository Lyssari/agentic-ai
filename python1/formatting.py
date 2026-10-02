def main():
    tokens = 12000
    rate = 2.00
    cost = tokens / 1_000_000 * rate
    print(f"{tokens} tokens at ${rate} per million = ${cost}")

    print()

    # Four main Format specs 
    print(f"{1234567.891:,.2f}")
    print(f"{0.0540:.4f}")
    print(f"{0.44:.0%}")
    print(f"{'tokens':>8}|{'cost':<6}|")

    print()

    # Build a two-row table
    print(f"{'tokens':>8} {'cost':>8}")
    print(f"{12000:>8,} {0.024:>8.4f}")
    print(f"{3000:>8,} {0.030:>8.4f}")


if __name__ == "__main__":
    main()