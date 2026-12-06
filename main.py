"""One-liner entry: the best one-line roast of overhyped AI agents.

Writes exactly one text line to $OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "Our agent 'replaced the team' — with a team whose only job is "
    "watching the agent pretend to replace the team."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, f"line must be 1-160 chars, got {len(text)}"
    assert text == text.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in text, "line must not contain a newline"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
