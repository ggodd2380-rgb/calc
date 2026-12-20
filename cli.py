"""Command-line interface for the arithmetic evaluator."""

import sys

from evaluator import evaluate
from parser import parse


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    source = " ".join(argv) if argv else sys.stdin.read()
    try:
        print(evaluate(parse(source)))
    except (ValueError, OverflowError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
