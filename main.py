# SPDX-License-Identifier: MIT
"""Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt, exactly as the
bounty gate expects: UTF-8 text, 1 to 180 characters, one line.
"""

import os

PREDICTION = (
    "In 2030, every family group chat will have four humans, six AI "
    "summaries, and one uncle losing a football argument to a bot he "
    "still thinks is his nephew."
)


def main() -> None:
    # Gate: 1-180 characters of UTF-8, not only white space, single line.
    # This prediction is 154 characters.
    assert 1 <= len(PREDICTION) <= 180
    assert PREDICTION.strip() == PREDICTION
    assert "\n" not in PREDICTION
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
