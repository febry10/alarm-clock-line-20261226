"""One line you say to your alarm clock — make.fun entry.

Writes a single half-asleep line to /output/entry.txt:
a snooze bargain with absurdly precise snooze math.
Pure standard library, deterministic, no network, no file reads.
"""

import os

LINE = (
    "One more snooze and I'll be up at 6:52 \u2014 "
    "eight whole minutes before seven, practically early."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, "line must be 1-160 characters"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
