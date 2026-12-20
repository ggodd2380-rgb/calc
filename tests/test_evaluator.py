import subprocess
import sys
from pathlib import Path

import pytest

from evaluator import evaluate
from parser import parse


@pytest.mark.parametrize(("source", "expected"), [
    ("1 + 2 * 3", 7), ("8 - 6 / 2", 5), ("8 % 3 * 2", 4),
    ("2 ** 3 ** 2", 512), ("-2 ** 2", -4), ("(-2) ** 2", 4),
    ("--3", 3), ("(1 + 2) * 3", 9), ("5 / 2", 2.5),
    (".5 + 1.25", 1.75), ("2 ** -2", .25),
])
def test_values(source, expected):
    assert evaluate(parse(source)) == expected


@pytest.mark.parametrize(("source", "message"), [
    ("", "Empty expression"), ("1 +", "ends unexpectedly"),
    ("(1 + 2", "Unbalanced parentheses"), ("1 + 2)", "Unmatched"),
    ("1 @ 2", "Unknown character '@' at position 2"),
    ("()", "Empty parentheses"), ("1 2", "Unexpected token"),
    ("1 / 0", "Division by zero"), ("5 % 0", "Division by zero"),
])
def test_errors(source, message):
    with pytest.raises(ValueError, match=message.replace("'", "\\'")):
        evaluate(parse(source))


ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args, input_text=None):
    return subprocess.run([sys.executable, str(ROOT / "cli.py"), *args],
                          input=input_text, text=True, capture_output=True, cwd=ROOT)


def test_cli_argument_success():
    result = run_cli("1 + 2 * 3")
    assert result.returncode == 0
    assert result.stdout.strip() == "7"
    assert result.stderr == ""


def test_cli_stdin_success():
    result = run_cli(input_text="5 / 2")
    assert result.returncode == 0
    assert result.stdout.strip() == "2.5"


@pytest.mark.parametrize("expression", ["1 +", "1 / 0", "1 @ 2"])
def test_cli_error_exit(expression):
    result = run_cli(expression)
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.strip()
