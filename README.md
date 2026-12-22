# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/649431326-commits/even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/649431326-commits/even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

## Problem

Input is one line of integers separated by single spaces: 1 to 500,000
integers, each up to 1,000 digits, the line up to 5,000,000 bytes, ending
with LF. Output the sum of the squares of the even integers (zero and
negative evens count, odds are ignored) as an exact decimal integer
followed by LF.

The grader places the test input in `/input/<id>.in` (the only file in
`/input`) and reads the answer from `/output/<id>.out` with the same id.
Time limit: 5s for large tests, 2s for small tests, including Python
start-up.

## Algorithm

`main.py` (Python 3.13, standard library only, no network) reads the
input as raw bytes and splits it on whitespace. For each token,
evenness is decided from the last byte before any conversion: ASCII
digit codes preserve parity (`'0'` is 48, `'1'` is 49, ...), so
`token[-1] & 1` is exactly the parity of the number, sign included.
Odd tokens — roughly half the input — are skipped without ever paying
for big-integer parsing. Only even tokens are converted with `int()`
and squared, accumulating an exact big-integer total (at most ~2,006
digits). `sys.set_int_max_str_digits(100000)` is set defensively so
conversion limits can never bite.

The core is a unit-testable `solve(data: bytes) -> int` function.

## Run / test

Grader mode (reads `/input/*.in`, writes `/output/*.out`):

```sh
python3 main.py
```

Local fallback — if there is no input directory, it reads stdin:

```sh
echo "1 2 3 4 -6 0" | python3 main.py   # -> 56
```

The directories can be overridden for simulation with
`MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`.

Tests (runnable with pytest or directly):

```sh
python3 -m pytest test_main.py
# or
python3 test_main.py
```

## License

MIT — see [LICENSE](LICENSE).
