"""fishbagfarewell — a bus explains itself, in one sentence."""

import os

ENTRY = (
    "I saw you waving with the same fish-market bag that dripped mackerel "
    "water down my aisle last Tuesday and left me smelling like low tide "
    "for three days, so I promoted myself to express and your stop is now "
    "a lovely twelve-minute walk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
