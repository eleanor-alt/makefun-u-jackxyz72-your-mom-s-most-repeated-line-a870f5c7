#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes the one sentence my mom has repeated ten thousand times —
word for word the way she says it, in Indonesian, at the dinner
table, every single day — to /output/entry.txt and prints it to
stdout. The exact detail is the phone: she says it while the rice
is going cold and I am still scrolling.
"""

import os

LINE = (
    "Taruh HP-nya, makan dulu — nasinya keburu dingin, "
    "kamu tuh tiap hari disuruh makan malah sibuk main HP!"
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1-200
    # characters that is not only white space. Refuse to write an
    # entry that would fail the gate instead of submitting junk.
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError(
            f"line must be 1-200 characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
