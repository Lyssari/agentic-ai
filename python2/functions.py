# function definitions
# for example, writing a recipe on an index card
def estimate_tokens(words):
    """Rough token estimate: 3 words is about 4 tokens."""
    return words * 4 // 3


# function that returns multiple values
def stats(text):
   # print(text.splitlines())
   # print(text.split())
    return len(text.splitlines()), len(text.split())

# optionally pass in punctuation parameter
def greet(name, punct="!"):
    return f"hi {name}{punct}"


def add_item(items, x):
    items.append(x)


def main():
    # call the function
    # "cook it!!!!!!"
    print(estimate_tokens(300))

    # var1, var2 = function that returns two values
    lines, words = stats("a b\nc")
    print(lines, words)
    print(greet("Sam"), greet("Sam", "?"))

    print()
    lst = []
    add_item(lst, 5)
    print(lst)



if __name__ == "__main__":
    main()