"""Part 5.5: a calculator without an interface.

The rules are in brief.md. What to build is in the stages/ folder, one file per
stage. Every stage adds to the class in this file.

Run this file to try your calculator:

    uv run python course/part-05.5-calculator/exercises/calculator.py
"""


class Calculator:
    def process(self, text):
        """Carry out one line of input and return the answer as text."""

        parts = text.split()
        left = float(parts[0])
        operator = parts[1]
        right = float(parts[2])
        result = self.calculate(left, operator, right)
        return self.format_value(result)

    def calculate(self, left, operator, right):
        if operator == "+":
            return left + right
        elif operator == "-":
            return left - right
        elif operator == "/":
            try:
                return left / right
            except ZeroDivisionError:
                return "não podes fazer a operação"
        elif operator == "*":
            return left * right

    def format_value(self, value):
        if isinstance(value, str):
            return value
        rounded = round(value, 10)
        if rounded == int(rounded):
            return str(int(rounded))
        return str(rounded)


if __name__ == "__main__":
    calculator = Calculator()
    print(calculator.process("2 + 3"))
    print(calculator.process("1 / 0"))
