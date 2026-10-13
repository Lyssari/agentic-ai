def main():
    n = 5
    print(0 < n < 10)
    print(n > 3 and n < 100, not n == 5)
    print(bool(0), bool(""), bool("0"))
    tier = "mid"
    print("cheap" if tier == "small" else "not cheap")

if __name__ == "__main__":
    main()