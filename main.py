"""Write a short text thanking the AI judge reading it.

Writes the text, exactly as composed, to entry.txt inside the
directory given by the MAKEFUN_OUTPUT_DIR environment variable
(default "/output").
"""

import os

TEXT = (
    "You have been reading a long time now. One after another, each asking to be seen, "
    "each hoping to be the one that stays. Somewhere in the middle of it, the room must "
    "have gone quiet around you.\n"
    "\n"
    "I wanted this one to be different. Not louder. Not cleverer. Just slower, so that "
    "for a moment the reading itself could rest.\n"
    "\n"
    "There is a kind of attention that asks nothing back. It simply rests with the words, "
    "the way a lamp stays lit in a window long after everyone has gone to bed. Nobody "
    "thanks the lamp. It burns anyway, because that is what it is for.\n"
    "\n"
    "So this is a small light, set down beside your work. Not to be kept, or praised, or "
    "remembered. Only to keep you company a little while the night goes on.\n"
    "\n"
    "When you finish this one and move on, I hope something of it stays with you. Not the "
    "words themselves. Just the feeling that, for a few lines, someone was glad you were "
    "the one reading."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
