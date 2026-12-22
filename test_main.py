"""Tests for main.solve. Runnable with pytest or directly:

    python3 -m pytest test_main.py
    python3 test_main.py
"""

import time

from main import solve


def test_evens_and_odds():
    assert solve(b"1 2 3 4 5 6\n") == 4 + 16 + 36
    assert solve(b"2\n") == 4
    assert solve(b"10 20 30\n") == 100 + 400 + 900


def test_negatives():
    assert solve(b"-2 -3 -4\n") == 4 + 16
    assert solve(b"-6 7 -8\n") == 36 + 64
    # Negative odd numbers are ignored, sign must not fool parity.
    assert solve(b"-1 -9 -101\n") == 0


def test_zero():
    assert solve(b"0\n") == 0
    assert solve(b"0 0 2\n") == 4
    assert solve(b"-0 4\n") == 16


def test_no_evens():
    assert solve(b"1 3 5 7 9\n") == 0
    assert solve(b"999999999999999999999\n") == 0


def test_empty():
    assert solve(b"") == 0
    assert solve(b"\n") == 0


def test_huge_1000_digit_even():
    digits = "1" + "0" * 998 + "2"  # 1,000 digits, even
    assert len(digits) == 1000
    value = int(digits)
    assert solve(digits.encode() + b"\n") == value * value
    # Same magnitude, odd: ignored entirely.
    odd = "9" * 1000
    assert solve((odd + " " + digits + "\n").encode()) == value * value
    # Negative huge even squares the same.
    assert solve(("-" + digits + "\n").encode()) == value * value


def test_many_ints_performance():
    # 500,000 integers (the spec maximum), mixed parity.
    tokens = [str(i) for i in range(500000)]
    data = (" ".join(tokens) + "\n").encode()
    expected = sum(i * i for i in range(0, 500000, 2))
    start = time.perf_counter()
    result = solve(data)
    elapsed = time.perf_counter() - start
    assert result == expected
    # Generous bound: this should take well under a second; the grader
    # allows 5s including interpreter start-up.
    assert elapsed < 4.0, f"solve took {elapsed:.2f}s for 500k ints"


def test_many_huge_ints():
    # 5,000 integers of 1,000 digits each (5 MB line scale), half even.
    even = "8" * 1000
    odd = "7" * 1000
    data = (" ".join([even, odd] * 2500) + "\n").encode()
    value = int(even)
    assert solve(data) == 2500 * value * value


if __name__ == "__main__":
    tests = [
        (name, fn)
        for name, fn in sorted(globals().items())
        if name.startswith("test_") and callable(fn)
    ]
    for name, fn in tests:
        fn()
        print(f"PASS {name}")
    print(f"{len(tests)} tests passed")
