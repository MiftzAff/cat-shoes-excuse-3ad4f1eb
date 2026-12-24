"""Write the cat-on-shoes excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — my cat is asleep on my shoes, and under house law "
    "moving her would make me the villain."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
