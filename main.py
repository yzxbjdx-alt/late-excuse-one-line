"""Write the one-line late excuse to /output/entry.txt."""

import os

ENTRY = (
    "A toddler on the bus pointed at me and said 'Again?' — "
    "I don't know that kid, but I got off two stops early to think about it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    print(f"wrote /output/entry.txt ({len(written)} characters)")


if __name__ == "__main__":
    main()
