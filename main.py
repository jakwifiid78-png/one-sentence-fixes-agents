"""One Sentence That Fixes Coding Agents: writes one system-prompt line.

The line targets three linked failure modes in one breath: hallucinated
APIs ("never invent"), over-engineering ("smallest change"), and broken
verification ("report only what their output proves") — the skipped loop
where an agent claims success without ever running anything.
"""

import os

LINE = (
    "Never invent an API or claim success: verify it exists, make the "
    "smallest change, run the relevant tests, and report only what their "
    "output proves."
)


def main():
    # Gate: one sentence, under 200 characters, no trailing newline.
    assert len(LINE) < 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
