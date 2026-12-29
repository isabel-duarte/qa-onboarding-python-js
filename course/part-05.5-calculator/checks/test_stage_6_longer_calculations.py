"""Checks for part 5.5, stage 6: longer calculations.

Run with: uv run pytest course/part-05.5-calculator/checks/test_stage_6_longer_calculations.py
"""

import pytest


@pytest.mark.parametrize(
    "text, expected",
    [
        ("42", "42"),
        ("1 + 2 + 3 + 4", "10"),
        ("10 - 3 - 2", "5"),
        ("100 / 10 / 2", "5"),
        ("2 + 3 * 4", "14"),
        ("2 * 3 + 4", "10"),
        ("20 - 6 / 2", "17"),
        ("8 / 4 * 2", "4"),
        ("2 * 3 + 4 * 5 - 6 / 3", "24"),
        ("1 - 2 * 3 + 4", "-1"),
    ],
)
def test_longer_calculations(new_session, text, expected):
    new_session().check(text, expected)


# def test_ans_in_longer_calculations(new_session):
#     session = new_session()
#     session.check("2 + 3", "5")
#     session.check("ans", "5")
#     session.check("1 + ans * 2", "11")


# @pytest.mark.parametrize(
#     "text, message",
#     [
#         ("2 + 3 *", "incomplete calculation: 2 + 3 *"),
#         ("2+3", "not a number: 2+3"),
#         ("1 + 5 / 0.0", "cannot divide by zero"),
#         ("5 / 0 + abc", "not a number: abc"),
#     ],
# )
# def test_errors_in_longer_calculations(new_session, text, message):
#     new_session().check_error(text, message)
