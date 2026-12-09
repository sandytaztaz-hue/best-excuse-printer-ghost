"""Best excuse for missing a deadline.

Writes one single-sentence excuse to entry.txt in the output directory.

The line is built as a two-beat excuse: the first beat is a believable
mistake (the file went to the printer instead of the client), and the
second beat twists it — the printer, a machine, is now "ghosting" the
sender like a person who won't reply. That personification is the joke:
the wrong recipient is not a person who got the wrong email, it is a
machine that refuses to answer. One sentence, 96 characters, every word
carrying weight, and sayable out loud in a single breath.
"""

import os

LINE = "I sent it to the printer instead of the client, and the printer has been ghosting me ever since."


def main():
    line = LINE

    # Gate checks: non-empty, at most 140 chars, exactly one sentence.
    assert line, "entry line must not be empty"
    assert len(line) <= 140, f"entry line is {len(line)} chars, over the 140-char limit"
    assert line.count(".") == 1 and line.endswith("."), "entry must be exactly one sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote entry.txt ({len(line)} chars): {line}")


if __name__ == "__main__":
    main()
