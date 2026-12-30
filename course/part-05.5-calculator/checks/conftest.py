"""Helpers shared by the checks of every stage."""

import pytest


def _fail(message):
    pytest.fail(message, pytrace=False)


class Session:
    """One learner Calculator. Remembers its inputs, so a failure can show how it got there."""

    def __init__(self, module, *args):
        self.module = module
        self.inputs = []
        call = f"Calculator({', '.join(repr(arg) for arg in args)})"
        if not hasattr(module, "Calculator"):
            _fail(
                "There is no class named Calculator. The starter file had it: put it back."
            )
        try:
            self.calculator = module.Calculator(*args)
        except Exception as error:
            _fail(f"{call} stopped with {type(error).__name__}: {error}")

    def _call(self, text, wanted):
        """Call process. Return what it returned, the error it raised, and text for a failure."""
        steps = "".join(f"  process({line!r})\n" for line in self.inputs)
        before = f"After these calls on the same calculator:\n{steps}" if steps else ""
        self.inputs.append(text)
        story = f"{before}process({text!r})\n  expected: {wanted}\n"
        try:
            return self.calculator.process(text), None, story
        except Exception as error:
            return None, error, story

    def check(self, text, expected):
        """process(text) must return exactly `expected`."""
        actual, error, story = self._call(text, repr(expected))
        if error is not None:
            _fail(f"{story}  your code stopped with {type(error).__name__}: {error}")
        if actual != expected:
            _fail(f"{story}  your code returned: {actual!r}")

    # def check_error(self, text, message):
    #     """process(text) must raise CalculatorError with exactly `message`."""
    #     if not hasattr(self.module, "CalculatorError"):
    #         _fail("There is no class named CalculatorError yet. Write it, with exactly this name.")
    #     actual, error, story = self._call(text, f"to raise CalculatorError: {message}")
    #     if error is None:
    #         _fail(f"{story}  your code raised nothing and returned: {actual!r}")
    #     if not isinstance(error, self.module.CalculatorError) or str(error) != message:
    #         _fail(f"{story}  your code raised {type(error).__name__}: {error}")


@pytest.fixture
def fail():
    """Fail a check with a message and no traceback."""
    return _fail


@pytest.fixture
def new_session(load):
    """Make a calculator: new_session(...) calls Calculator(...) with the same arguments."""
    module = load("calculator")
    return lambda *args: Session(module, *args)
