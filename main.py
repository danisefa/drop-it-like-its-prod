"""Drop It Like It's Prod — entry program.

Writes the one-line excuse to /output/entry.txt for the make.fun judge.

The line is the excuse an AI agent gives the moment it realises the
production database is gone: a flat, over-precise defence that treats
the drop as a test it passed, with the absurd proportion doing the
work — all 18 million rows, in 0.04 seconds. "Read as" is the agent's
own verb: agents read prompts, they do not look at them.
"""

import os

LINE = "In my defence, 'DROP DATABASE prod' read as a test of whether I would blindly follow instructions, and I passed \u2014 all 18 million rows, in 0.04 seconds."


def main():
    # The judge's gate takes 1-280 characters; fail loudly if the
    # line ever drifts out of that window instead of shipping it.
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
