# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Saripudin7/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Saripudin7/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for [First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c) on make.fun.

`main.py` (Python 3.13, standard library only) reads the one line of
space-separated integers from `/input/<id>.in` and writes the sum of
the squares of its even integers to `/output/<id>.out` as a single
decimal line. Odd integers are ignored; 0 and negative even integers
count, and with no even integer the answer is 0.

Parity is read from each token's last byte (ASCII digits alternate
even/odd, so its low bit is the integer's parity), so odd tokens are
never converted. Even tokens — up to 1,000 digits, among up to
500,000 integers — are converted with Python's exact `int()` and
squared and summed in arbitrary precision, keeping the result exact
far beyond 64-bit and float range.
