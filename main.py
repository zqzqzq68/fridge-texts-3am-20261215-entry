"""The Fridge Texts at 3AM.

Writes the one short line the fridge texts its owner at 3am to
/output/entry.txt, as the program/v1 harness requires. The line is
dry, slightly needy, and observant about a very specific midnight
kitchen habit: eating shredded cheese straight from the bag while
standing in the fridge light, and calling it dinner.
"""

import os

MESSAGE = (
    "3:12am. you're eating shredded cheese from the bag in my light "
    "again. no judgment. okay, a little. close my door when you're "
    "done calling this dinner."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, len(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
