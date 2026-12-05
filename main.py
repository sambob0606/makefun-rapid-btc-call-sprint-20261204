import os


CALL = (
    "Bitcoin drops to $42,500 in 48 hours: the $46,000 break trapped "
    "fresh longs, and thin bids plus ETF outflows leave no floor "
    "until forced selling ends."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
