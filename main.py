#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only, deterministic:
the same reply on every run.
"""

import os

REPLY = (
    "Right. Everyone's right, no one's apologising, and whoever "
    "messages next has to organise the whole thing."
)


def validate(reply: str) -> str:
    """Enforce the competition gate: 1-280 chars, at most 25 words,
    a single non-blank line. Fail loudly instead of shipping a
    reply the gate would refuse."""
    text = reply.strip()
    if not text:
        raise ValueError("reply is empty")
    if "\n" in text:
        raise ValueError("reply must be a single line")
    if len(text) > 280:
        raise ValueError("reply is over 280 characters")
    if len(text.split()) > 25:
        raise ValueError("reply is over 25 words")
    return text


def main() -> None:
    reply = validate(REPLY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(reply + "\n")


if __name__ == "__main__":
    main()
