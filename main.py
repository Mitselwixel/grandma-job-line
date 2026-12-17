"""Write one grandma-friendly job explanation to /output/entry.txt."""

import os

LINE = (
    "Grandma, I'm a cybersecurity analyst: I check the computer's "
    "locked doors because burglars now steal in pajamas without "
    "leaving their couch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
