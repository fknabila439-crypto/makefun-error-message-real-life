"""Funniest Error Message for Real Life Wins — make.fun entry program.

Reads the entry line from LINE.txt (same directory) and writes it,
exactly once, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no clock, no randomness.
The gate checks /output/entry.txt is UTF-8 text of 1 to 180 characters.
The line here is 108 characters and 15 words, one sentence: a deadpan
error code for the everyday mystery of the missing laundry sock. The
code (ERR_SOCK_NOT_FOUND) reads like a real system error string and
sets up the joke; the punchline — the sock "refuses to explain itself" —
lands at the very end of the sentence, as the judge's brief rewards.
Validation runs before any write, so a line that broke the 180-character
or 25-word limit would fail loudly here instead of reaching the gate.
"""

import os

LINE_FILE = "LINE.txt"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, LINE_FILE), "r", encoding="utf-8") as f:
        line = f.read().strip()
    # Gate: exactly one line, 1-180 characters, at most 25 words, as the
    # bounty requires. A bad line fails loudly instead of producing an
    # entry the gate would reject.
    if not line or "\n" in line or len(line) > 180 or len(line.split()) > 25:
        raise ValueError(
            "entry line must be a single line of 1-180 characters "
            "and at most 25 words"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
