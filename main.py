"""First-to-Pass Even-Square Sum.

Reads one line of space-separated integers (up to 500,000 integers, each
up to 1,000 digits) and outputs the sum of the squares of the even
integers among them. Zero and negative evens count; odd integers are
ignored. The result is an exact big integer followed by a newline.

Grader contract:
  * Input is the only file in ``/input/<id>.in``.
  * The answer goes to ``/output/<id>.out`` (same id).
  * stdin is closed in the grader.

For local testing, ``MAKEFUN_INPUT_DIR`` / ``MAKEFUN_OUTPUT_DIR`` may
override the directories, and if the input directory does not exist the
program falls back to reading stdin and printing to stdout.

Algorithm:
  Split the raw input bytes on whitespace. For each token, decide
  evenness from its last digit byte (``0 2 4 6 8``) *before* any
  conversion, so odd tokens (roughly half the input) never pay the cost
  of big-integer parsing. Only even tokens are converted with ``int()``
  and squared. This keeps the worst case -- 500k tokens / 5 MB -- well
  inside the time limit, including Python start-up.

Python 3.13, standard library only, no network.
"""

import os
import sys

# Input tokens are at most 1,000 digits and the answer is at most about
# 2,006 digits, both under the default limit, but raise it anyway so a
# slightly out-of-spec input can never crash the conversion.
sys.set_int_max_str_digits(100000)


def solve(data: bytes) -> int:
    """Return the sum of squares of the even integers in ``data``.

    ``data`` is the raw input: integers separated by single spaces and
    terminated by LF. Whitespace splitting also tolerates any other
    spacing, and an empty input yields 0.
    """
    total = 0
    for token in data.split():
        # Evenness is decided by the final digit; skip odds without
        # converting them at all. ASCII digit codes preserve parity
        # ('0' is 48, '1' is 49, ...), so the low bit of the last byte
        # is exactly the parity of the number -- a single integer op
        # instead of a membership test, and it also handles a leading
        # '-' for negative numbers for free.
        if not token[-1] & 1:
            value = int(token)
            total += value * value
    return total


def _run_grader(input_dir: str, output_dir: str) -> bool:
    """Run the /input -> /output contract. Return False if no input."""
    try:
        names = os.listdir(input_dir)
    except (FileNotFoundError, NotADirectoryError):
        return False
    inputs = [name for name in names if name.endswith(".in")]
    if not inputs:
        return False
    # The spec guarantees exactly one input file.
    name = inputs[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    answer = str(solve(data)).encode("ascii") + b"\n"
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(answer)
    return True


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if _run_grader(input_dir, output_dir):
        return 0
    # Local fallback: no grader input present, use stdin/stdout.
    data = sys.stdin.buffer.read()
    sys.stdout.write(str(solve(data)) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
