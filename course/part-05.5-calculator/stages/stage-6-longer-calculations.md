# Stage 6: longer calculations

Two numbers are not enough. A calculation can now have any number of operators, and it can also be a single number or `ans`.

| Input | Returns |
|---|---|
| `42` | `42` |
| `10 - 3 - 2` | `5` |
| `2 + 3 * 4` | `14` |
| `8 / 4 * 2` | `4` |
| `2 * 3 + 4 * 5 - 6 / 3` | `24` |

`*` and `/` come before `+` and `-`. Operators of the same rank go from left to right. There are no brackets.

The errors stay the same, with one change: a complete calculation now has an odd number of parts, not always three. So `2 + 3 *` is incomplete, and `2+3` without spaces is a single part that gives `not a number: 2+3`. The order in which you look for problems still holds, for the whole line: `5 / 0 + abc` gives `not a number: abc`.

Work out `2 * 3 + 4 * 5 - 6 / 3` on paper first and watch what you do. Most people go over it twice: once for every `*` and `/`, which leaves `6 + 20 - 2`, and once more for the rest. Your code can do the same.

Two things that help:

- In a calculation, the numbers are at positions 0, 2, 4 and the operators at 1, 3, 5. `position % 2` is 0 for the even ones.
- You can replace an item in a list the way you replace a value in a dict: `terms[-1] = 12` changes the last item.

Where to look things up: `for` loops are in [part 3](../../part-03-collections-and-loops/lesson.md#2-for-loops), `range` is in [part 4](../../part-04-functions-and-files/lesson.md#counting-with-range).

## Check it

```bash
uv run pytest course/part-05.5-calculator/checks/test_stage_6_longer_calculations.py
```

Run the earlier checks too, then hand it in as the [brief](../brief.md#handing-in-a-stage) describes:

```bash
uv run pytest course/part-05.5-calculator/checks
```

This is the last stage, and the end of phase 1.
