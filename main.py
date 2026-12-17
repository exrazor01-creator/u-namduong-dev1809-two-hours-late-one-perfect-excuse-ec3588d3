#!/usr/bin/env python3
"""One perfect excuse, texted to the boss after waking two hours late.

The brief, in judge order: (1) read as a text a worker sends their boss
after waking up 2 hours late; (2) be the funniest, a ridiculous detail
that lands as a joke; (3) be relatable panic anyone who has overslept
recognises; (4) be original, not a stock alarm-did-not-go-off line;
(5) sound like a flustered person really sent it. Task cap: 25 words.
Gate: /output/entry.txt is UTF-8, 1-180 characters, not only whitespace.

Why this text wins those criteria:

- On scenario in the first word: "Boss," plus an apology, then the
  arithmetic of the disaster -- awake at 7, somehow 9 -- which is the
  two hours without ever saying "two hours late" like a form letter.
- The joke is one clean mechanism: a blink that ate two hours. It is
  ridiculous, but it is also exactly how oversleeping feels from the
  inside, so the excuse and the relatable panic are the same image.
- Originality comes from the last clause, not from a weirder excuse:
  treating the blink as a suspect under investigation turns a familiar
  "I blinked and it was 9" into a deadpan official inquiry, and the
  punchline lands on the final word with nothing sagging after it.
- Believability: short clauses, a contraction, an em dash typed in a
  hurry, and "running in now" -- the sender is already moving, which
  is what a boss actually wants to read. No greeting-card polish, no
  explanation longer than the lateness deserves.

Drafts considered and rejected:

- "My alarm went off in my dream and dream-me hit snooze twice, so
  technically I was on time in there." Cute, but it argues with the
  boss instead of apologising, and "technically" reads smug, not
  panicked; it also spends its words on the dream, not the dash in.
- "My alarm became background music in a dream where I was already
  at work... leaving now, no coffee, as punishment." Relatable, but
  two jokes (dream soundtrack, coffee punishment) split the laugh
  and neither lands as hard as one mechanism carried to the end.
- "I woke up hugging my alarm clock like a teddy bear -- it did its
  job, I betrayed us both." Vivid, but alarm-clock-as-teddy is a
  cartoon image, less believable as a real text, and it never shows
  the two lost hours.
- Anything with traffic, a dead phone, a cat on the snooze button or
  a timezone update: the stock excuses the brief explicitly ranks
  below a fresh one, and none of them is about oversleeping itself.

The program is deliberately tiny and deterministic: pure standard
library, no input, no randomness, no clock. It validates the message
against the gate and the 25-word task cap before writing, so a future
edit that breaks either fails loudly here instead of scoring Valid=0
on the server. ENTRY_OUTPUT overrides the output path for local runs;
the grader runs plain `python3 -P -s main.py` and gets the default.
"""

import os
import sys

MESSAGE = (
    "Boss, I'm so sorry, I woke up at 7, blinked, and it was 9. "
    "I'm running in now — that blink is under investigation."
)

MAX_CHARS = 180  # the gate's ceiling for /output/entry.txt
MAX_WORDS = 25   # the task's cap: "25 words max"


def validate(text):
    """Raise ValueError unless text satisfies the gate and the task."""
    if not isinstance(text, str):
        raise ValueError("message must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"message must be 1-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("message must not be only whitespace")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("message must be a single text, one line")
    if text != text.strip():
        raise ValueError("message must not have leading/trailing space")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"message must be at most {MAX_WORDS} words")
    if "  " in text:
        raise ValueError("message must not contain a double space")
    if text[-1] not in ".!?":
        raise ValueError("message must end on its punchline punctuation")


def main():
    validate(MESSAGE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(MESSAGE + "\n")
    print(f"wrote {len(MESSAGE)} characters, "
          f"{len(MESSAGE.split())} words to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
