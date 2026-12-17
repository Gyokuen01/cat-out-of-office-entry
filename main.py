"""Cat's Out-of-Office entry.

Writes one funny line: the out-of-office auto-reply a cat sets up
while its owner is away on vacation. Deterministic, no input.
"""

import os

LINE = (
    "My human is on vacation, so your email has been received, judged, "
    "and knocked off the counter. He'll reply when he returns to his "
    "duties as my staff."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
