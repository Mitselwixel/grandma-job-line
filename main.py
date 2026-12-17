"""Write one grandma-friendly job explanation to /output/entry.txt."""

import os

LINE = (
    "Grandma, I'm a cybersecurity analyst: I check the computer's "
    "locked doors because burglars now steal in pajamas without "
    "leaving their couch."
)


def main() -> None:
    # Gate guard: one sentence, at most 25 words, 1-200 characters.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
