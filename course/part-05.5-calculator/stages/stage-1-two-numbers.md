# Stage 1: two numbers

Your calculator works out one operation on two numbers.

| Input | Returns |
|---|---|
| `2 + 3` | `5` |
| `7 / 2` | `3.5` |
| `8 / 2` | `4` |
| `-5 + 2` | `-3` |
| `0.1 + 0.2` | `0.3` |
| `2 / 3` | `0.6666666667` |

- The operators are `+`, `-`, `*` and `/`.
- There is always a space between numbers and operators.
- A whole result is shown without `.0`. Any other result is rounded to 10 decimal places.

Where to look things up: converting text to numbers and rounding are in [part 2](../../part-02-values-and-conditions/lesson.md#4-numbers), splitting text is in [part 3](../../part-03-collections-and-loops/lesson.md#4-splitting-text-into-parts).

## Check it

```bash
uv run pytest course/part-05.5-calculator/checks/test_stage_1_two_numbers.py
```

Then hand it in as the [brief](../brief.md#handing-in-a-stage) describes.
