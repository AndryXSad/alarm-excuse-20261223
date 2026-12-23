"""Write one guilty alarm-clock excuse to the grader's output file.

Design: the clock confesses that it snoozed itself at a concrete time,
then lands the twist -- the sleeper was dreaming of being on time, so
ringing would have ruined the only punctual version of them. The line
is fixed so every run produces byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I hit snooze on myself at 7:00: you were dreaming you were "
    "on time, and I couldn't ruin the only version of you that was."
)


def output_path() -> Path:
    """Return entry.txt inside MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be one line of 1 to 160 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
