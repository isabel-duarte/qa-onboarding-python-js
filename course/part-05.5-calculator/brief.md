# Part 5.5: build a calculator

This part has no lesson. You build one larger program with what you know from parts 2 to 5.

The calculator has no buttons and no window. It is a class with a method named `process`. You give `process` a line of text, and it gives you the answer as text:

```python
calculator = Calculator()
print(calculator.process("2 + 3"))
print(calculator.process("10 / 4"))
```

Output:

```text
5
2.5
```

## Rules

- Work in `exercises/calculator.py`. `Calculator` and `process` keep their names. Everything else is yours to design.
- `process` always **returns text**. It does not print.
- Do not use `eval`. It is a Python function that runs text as code. It would do most of the work for you, and it would run anything else a user typed too.
- Give each job its own method. If `process` grows past about 15 lines, move something out of it.

## How this part works

You get this part one stage at a time. Your mentor gives you the next stage when the one before it is finished. You do not know what is coming, and that is on purpose: on a real project, new requirements arrive when the code already exists.

A stage is two files:

| File | What it is |
|---|---|
| `stages/stage-1-....md` | What the calculator has to do now, with examples |
| `checks/test_stage_1_....py` | The checks for that stage |

Every stage adds to the same `Calculator` class. That has two consequences:

- **Everything that worked must keep working.** When a stage is done, run the checks of the earlier stages too.
- **You will change code you already finished.** A new stage may not fit the way you wrote the last one. Reorganise the code first, run the old checks to see that nothing broke, and then add the new part.

Start with [stage 1](stages/stage-1-two-numbers.md).

## Handing in a stage

Each stage has its own branch and its own pull request, as described in the [learner guide](../../docs/learner-guide.md#handing-in). For stage 1:

```bash
git switch main
git pull
git switch -c part-05.5-stage-1-yourname
```

Before you hand in:

1. Run every check you have so far:

   ```bash
   uv run pytest course/part-05.5-calculator/checks
   ```
