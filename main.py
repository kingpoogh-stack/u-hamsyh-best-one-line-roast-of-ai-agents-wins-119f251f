"""Roast entry for "Best One-Line Roast of AI Agents Wins".

The whole deliverable is one single-line roast, saved as plain text
in entry.txt under the output folder. The folder comes from the
OUTPUT_DIR environment variable and falls back to /output.
"""

import os
import sys

MAX_CHARS = 160

ROAST = (
    "Our agent 'replaced the team' — with a team whose only job is "
    "watching the agent pretend to replace the team."
)


def check_line(line: str) -> str:
    """Make sure the roast is one clean line within the length cap."""
    cleaned = line.strip()
    if cleaned != line:
        raise ValueError("roast must not start or end with whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("roast must be a single line, no line breaks")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"roast must be 1-{MAX_CHARS} characters, got {len(cleaned)}"
        )
    # The entry is one sentence: exactly one sentence-ending mark,
    # and it must sit at the very end of the line.
    terminators = sum(cleaned.count(mark) for mark in ".!?")
    if terminators != 1 or cleaned[-1] not in ".!?":
        raise ValueError("roast must be exactly one sentence")
    return cleaned


def save_line(line: str, folder: str) -> str:
    """Write the roast to entry.txt inside folder, creating it if needed."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    return target


def run() -> int:
    roast = check_line(ROAST)
    folder = os.environ.get("OUTPUT_DIR") or "/output"
    target = save_line(roast, folder)
    print(f"Saved a {len(roast)}-character roast to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
