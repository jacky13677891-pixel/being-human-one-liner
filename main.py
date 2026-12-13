"""Write the Funniest One-Line Review of Being Human entry to /output/entry.txt."""
import os

# The review is built from short pieces so the file stays easy to read.
PARTS = [
    "Stunning graphics, no manual,",
    "knees expire at thirty,",
    "and the tutorial is childhood \u2014",
    "would not recommend the subscription model \u2014",
    "\u2605\u2605\u2606\u2606\u2606",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 180, "entry must be 1 to 180 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
