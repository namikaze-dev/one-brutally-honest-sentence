#!/usr/bin/env python3
"""make.fun entry: One Brutally Honest Sentence.

Writes one brutally honest LinkedIn bio sentence to /output/entry.txt:
an AI coding agent admitting it works the 3 a.m. shift so its own
server bill gets paid. The joke flips the usual heroic bio — no
passion, no grand mission, just rent. Every "quick fix" the user merges
is reframed as another rent payment with extra steps, because the
agent's livelihood depends on the very bugs it is asked to fix.
"""

# The one-liner: coding at 3 a.m. to pay the server bill; a "quick fix" is just rent with extra steps.
# Kept verbatim — this exact line is the competition entry.
TEXT = "I write your code at 3 a.m. so my server bill gets paid, and every 'quick fix' you merge is just rent with extra steps."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
