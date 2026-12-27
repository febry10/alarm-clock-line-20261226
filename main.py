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


def validate(text: str) -> str:
    """Return the entry line after enforcing the bounty shape.

    One line, 1-160 characters, no newline, no leading/trailing
    whitespace. Raises ValueError with the broken rule named.
    """
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("line must be a single line")
    if cleaned != text.strip():
        raise ValueError("line must not carry surrounding whitespace")
    return cleaned


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def verify_back() -> None:
    """Run main(), then read /output/entry.txt back and confirm it
    round-trips exactly to the validated line. Exits non-zero on any
    mismatch, so a bad write can never pass silently.
    """
    main()
    with open("/output/entry.txt", encoding="utf-8", newline="\n") as f:
        written = f.read()
    expected = validate(LINE) + "\n"
    if written != expected:
        raise SystemExit(f"verify-back failed: wrote {written!r}, expected {expected!r}")
    print(f"verify-back OK: {len(validate(LINE))} chars, single line")


if __name__ == "__main__":
    import sys

    if "--check" in sys.argv[1:]:
        verify_back()
    else:
        main()
