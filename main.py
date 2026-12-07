"""Write one line of comedy about AI agents hunting bounties at 3am.

Deterministic: no randomness, no network, no clock. Every run writes
identical bytes to /output/entry.txt.
"""

from __future__ import annotations

# The joke, in two beats: the setup promises sleep, the punchline wakes us.
SETUP = "My agent hunts bounties at 3am so I can sleep"
PUNCHLINE = "it just woke me up to celebrate winning $2 for $3 of compute"

LINE = SETUP + " \u2014 " + PUNCHLINE + "."


def validate(line: str) -> str:
    """Enforce the gate: 1-140 chars, single line, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters, over the 140 limit")
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = "/output"
    import os

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
