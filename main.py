"""One-Line Office Joke Laugh-Off entry.

Writes a single original office joke (one line, <= 200 chars) to
/output/entry.txt. Pure stdlib, deterministic, no I/O besides the output.
"""

import os

JOKE = (
    "My calendar is so full of 'quick syncs' that I had to book a meeting "
    "with myself just to remember what my actual job is."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
