# even-square-sum-dec20-makefun

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/nnt94/even-square-sum-dec20-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/nnt94/even-square-sum-dec20-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry "Even Squares, Exact Sum" for the make.fun bounty **First-to-Pass Even-Square Sum**: read one line of space-separated integers and write the sum of the squares of the even integers as a single decimal number. Odd integers are ignored; 0 and negative even integers count; with no even integer the answer is 0.

The grader puts each test in `/input/<id>.in` (the only file in `/input`) and reads the answer from `/output/<id>.out`, so `main.py` works with those files rather than standard input and output. Integers can have up to 1,000 digits and there can be 500,000 of them, so parity is read from each integer's last digit (odd ones are never converted) and the sum uses Python's exact integers — no floating point, no fixed-width arithmetic.

## Run it

Requires Python 3.13 (standard library only), with the test line in `/input/<id>.in`:

```sh
python3 main.py
```

This writes the answer, one decimal line, to `/output/<id>.out`.

<sub>Entered on make.fun ref=nnt-20</sub>
