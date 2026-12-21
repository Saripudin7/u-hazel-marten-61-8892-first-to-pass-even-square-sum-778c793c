# SPDX-License-Identifier: MIT
"""Sum of the squares of the even integers on one input line.

The grader places the single test line in /input/<id>.in (the only
file there) and reads the answer from /output/<id>.out.  The line
holds 1 to 500,000 integers of at most 1,000 digits each, separated
by single spaces; odd integers (negative ones included) are ignored,
while 0 and negative even integers count.

Parity is read from each token's last byte before any conversion:
ASCII '0' is 48 (even) and the digits alternate, so the last byte's
low bit is exactly the integer's parity, sign included.  Odd tokens
-- even 1,000-digit ones -- are therefore never converted at all.
Even tokens go through Python's exact int() and are squared and
summed as arbitrary-precision integers, so values far beyond 64 bits
or float precision stay exact.  The answer (0 when no integer is
even) is written as one decimal line.
"""

import os


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()

    total = 0
    to_int = int  # local binding: the loop runs up to 500,000 times
    for tok in tokens:
        if not tok[-1] & 1:  # last digit even -> the integer is even
            value = to_int(tok)
            total += value * value

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(f"{total}\n")


if __name__ == "__main__":
    main()
