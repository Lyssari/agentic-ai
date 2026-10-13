def main():
    x = 42
    print(type(x))
    x = "forty-two"
    print(type(x))
    # / always produces a float
    # // is integer division
    print( 7 / 2, 7 // 2, 7 % 2, 2 ** 10)
    print(10 ** 30)

    print()

    # Python never converts a number to a string for you - you say str() or use an f-string
    # print("tokens: " + 12)
    print("tokens: " + str(12))
    print(f"tokens: {12}")


if __name__ == "__main__":
    main()