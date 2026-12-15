#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt in the output directory."""

import os
import sys

# Draft winner from the candidate round: on time, wrong room, and the
# wasted preparation is the sting. Kept to one sentence so it reads as
# a message someone would actually send after the call.
EXCUSE = (
    "Sorry — I joined the wrong 9 AM call and gave my update "
    "to strangers too polite to interrupt me."
)


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def check_gate(text):
    # Gate: UTF-8 text of 1 to 120 characters, not only whitespace,
    # and a single line with no trailing newline.
    assert 1 <= len(text) <= 120, f"entry is {len(text)} characters"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry is not one line"


def main():
    check_gate(EXCUSE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXCUSE, "entry.txt does not match the excuse line"
    check_gate(written)


if __name__ == "__main__":
    main()
