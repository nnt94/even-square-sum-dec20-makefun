"""First-to-Pass Even-Square Sum.

The grader puts each test's one line of space-separated integers in
/input/<id>.in (the only file in /input) and reads the answer from
/output/<id>.out. Standard input is closed and standard output is not
read, so this program works with those files, not stdin/stdout.

It writes the sum of the squares of the even integers as one decimal
line. Odd integers are ignored; 0 and negative even integers count
(-2 adds 4, 0 adds 0), and with no even integer the answer is 0.

Integers can have up to 1,000 digits and there can be 500,000 of them,
so the sum uses Python's exact integers -- never floating point or
fixed-width arithmetic, which would round or wrap on the large tests.
"""

from os import environ, listdir, makedirs
from os.path import join

# On the grader these are /input and /output (a container also sets
# the variables to those paths). grade-local's process driver mounts
# nothing there and hands the directories over in these variables
# instead, so read each one and fall back to the mounted path.
INPUT_DIR = environ.get("MAKEFUN_INPUT_DIR") or "/input"
OUTPUT_DIR = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

# Byte values of the even decimal digits. An integer is even exactly
# when its last digit is one of these, whatever its sign or length,
# so odd integers -- including 1,000-digit ones -- are skipped without
# ever being converted.
EVEN_LAST_DIGITS = b"02468"


def solve(data):
    """Return the sum of the squares of the even integers in data.

    data is the raw input bytes: integers separated by whitespace.
    Splitting on any whitespace also accepts a missing final line
    feed and stray extra spacing, neither of which the tests contain.
    Empty input has no even integers, so it sums to 0.
    """
    # Bind the hot names locally: with up to 500,000 integers this
    # loop is the whole run, and it should finish far inside the
    # 5-second large-test limit even on a slow grader.
    even_last_digits = EVEN_LAST_DIGITS
    to_int = int
    total = 0
    for token in data.split():
        if token[-1] in even_last_digits:
            value = to_int(token)
            total += value * value
    return total


def main():
    # /input holds exactly one file, <id>.in; the answer goes to
    # /output/<id>.out with the same id.
    names = [name for name in listdir(INPUT_DIR) if name.endswith(".in")]
    if not names:
        names = listdir(INPUT_DIR)
    name = sorted(names)[0]

    with open(join(INPUT_DIR, name), "rb") as handle:
        data = handle.read()

    answer = str(solve(data)).encode("ascii") + b"\n"

    makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(join(OUTPUT_DIR, out_name), "wb") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
