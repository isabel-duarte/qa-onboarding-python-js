"""Checks for part 5.5, stage 1: two numbers.

Run with: uv run pytest course/part-05.5-calculator/checks/test_stage_1_two_numbers.py
"""

import ast

import pytest


@pytest.mark.parametrize(
    "text, expected",
    [
        ("2 + 3", "5"),
        ("10 - 4", "6"),
        ("6 * 7", "42"),
        ("7 / 2", "3.5"),
        ("8 / 2", "4"),
        ("3 - 10", "-7"),
        ("-5 + 2", "-3"),
        ("4 - -4", "8"),
        ("1.5 * 2", "3"),
        ("0.1 + 0.2", "0.3"),
        ("2 / 3", "0.6666666667"),
        ("  2   +  3 ", "5"),
        ("0 * 5", "0"),
    ],
)
def test_two_numbers(new_session, text, expected):
    new_session().check(text, expected)


def test_does_not_use_eval(load, target_dir, fail):
    load("calculator")  # reports a file that is not valid Python in a readable way
    for node in ast.walk(ast.parse((target_dir / "calculator.py").read_text())):
        if isinstance(node, ast.Name) and node.id in ("eval", "exec"):
            fail(f"calculator.py uses {node.id}(). Work the answer out in your own code.")
