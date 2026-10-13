def main():
    tier = "huge"
    if tier == "small":
        rate_in, rate_out = 1.00, 5.00
    elif tier == "mid":
        rate_in, rate_out = 2.00, 10.00
    elif tier == "flagship":
        rate_in, rate_out = 5.00, 25.00
    else:
        print(f"Unknown tier: {tier}")
        return
    print(f"{tier}: ${rate_in}/M in, ${rate_out}/M out")


if __name__ == "__main__":
    main()