"""Write the one-line entry for the grandma job bounty.

The line names the job up front, then lets grandma's own rocking
chair deliver the sting against the modern price tag.
"""

import os

LINE = (
    "Grandma, I'm a baby sleep coach: rich parents pay me $300 to teach "
    "their baby what your rocking chair and humming did free in 1968."
)


def main() -> None:
    encoded = LINE.encode("utf-8")
    assert 1 <= len(encoded) <= 200, "entry must be 1-200 UTF-8 bytes"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE.strip() == LINE and LINE.endswith("."), "one tidy sentence"
    assert LINE.count(".") == 1, "exactly one sentence-ending full stop"
    words = LINE.split()
    assert len(words) <= 25, "entry must be at most 25 words"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(f"chars={len(LINE)} bytes={len(encoded)} words={len(words)}")


if __name__ == "__main__":
    main()
