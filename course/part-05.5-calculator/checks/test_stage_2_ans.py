"""Checks for part 5.5, stage 2: ans.

Run with: uv run pytest course/part-05.5-calculator/checks/test_stage_2_ans.py
"""

def test_ans_is_the_previous_result(new_session):
    session = new_session()
    session.check("2 + 3", "5")
    session.check("ans * 2", "10")
    session.check("ans + ans", "20")
    session.check("100 - ans", "80")


def test_ans_can_be_zero(new_session):
    session = new_session()
    session.check("5 - 5", "0")
    session.check("ans + 1", "1")


def test_ans_is_not_rounded(new_session):
    session = new_session()
    session.check("1 / 3", "0.3333333333")
    session.check("ans * 3", "1")


def test_calculators_do_not_share_ans(new_session):
    first = new_session()
    second = new_session()
    first.check("2 + 3", "5")
    second.check("10 + 1", "11")
    first.check("ans + 0", "5")
    second.check("ans + 0", "11")
