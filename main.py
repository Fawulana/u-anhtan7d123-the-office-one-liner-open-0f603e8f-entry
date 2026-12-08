# SPDX-License-Identifier: MIT
"""The Office One-Liner Open entry.

Writes one original, deterministic office joke to /output/entry.txt.

The joke is a fixed string: no randomness, no network, no clock, no
environment input, so every run writes the exact same bytes.
"""

import os

JOKE = (
    "I declined a meeting that had no agenda. "
    "The organizer re-invited me with one: "
    "'discuss the meeting you declined.'"
)


def main() -> None:
    # Self-check the gate before writing: 1-280 chars, single line.
    assert 1 <= len(JOKE) <= 280, "joke out of gate range"
    assert "\n" not in JOKE, "joke must be a single line"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
