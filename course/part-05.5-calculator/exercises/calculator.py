"""Part 5.5: a calculator without an interface.

The rules are in brief.md. What to build is in the stages/ folder, one file per
stage. Every stage adds to the class in this file.

Run this file to try your calculator:

    uv run python course/part-05.5-calculator/exercises/calculator.py
"""

import json
from pathlib import Path


class Calculator:
    def process(self, text):
        """Carry out one line of input and return the answer as text."""

        parts = text.split()
        terms = self.multiply_and_divide(parts)
        result = self.add_and_subtract(terms)
        self.result = result
        self.result_list.append({"operation": text, "result": self.result})
        return self.format_value(result)

    def multiply_and_divide(self, parts):
        terms = [self.read_number(parts[0])]
        for position in range(1, len(parts), 2):
            operator = parts[position]
            number = self.read_number(parts[position + 1])
            if operator == "*" or operator == "/":
                terms[-1] = self.calculate(terms[-1], operator, number)
            else:
                terms.append(operator)
                terms.append(number)
        return terms

    def add_and_subtract(self, terms):
        result = terms[0]
        for position in range(1, len(terms), 2):
            result = self.calculate(result, terms[position], terms[position + 1])
        return result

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

    def __init__(self):
        self.result = 0
        self.result_list = []

    def format_value(self, value):
        if isinstance(value, str):
            return value
        rounded = round(value, 10)
        if rounded == int(rounded):
            return str(int(rounded))
        return str(rounded)

    def read_number(self, part):
        if part == "ans":
            return self.result
        return float(part)

    def save(self):
        path = Path("result.json")
        path.write_text(json.dumps(self.result_list, indent=2))


if __name__ == "__main__":
    calculator = Calculator()

    print(calculator.process("1 / 0"))
    print(calculator.process("2 + 3"))
    print(calculator.process("6 * 3"))
    print(calculator.save())
