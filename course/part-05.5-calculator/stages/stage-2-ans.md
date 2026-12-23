# Stage 2: `ans`

`ans` stands for the previous result. It can be used anywhere a number can.

| Input, one after the other | Returns |
|---|---|
| `2 + 3` | `5` |
| `ans * 2` | `10` |
| `ans + ans` | `20` |

- The first calculation always uses plain numbers. You do not have to handle `ans` before there is a result.
- `ans` is the exact result, not the rounded text. After `1 / 3`, `ans * 3` returns `1`.
- Two calculators do not share their `ans`.

Where to look things up: `__init__`, `self` and attributes are in [part 5](../../part-05-errors-and-classes/lesson.md#3-reading-classes).

## Check it

```bash
uv run pytest course/part-05.5-calculator/checks/test_stage_2_ans.py
```

Run the earlier checks too, then hand it in as the [brief](../brief.md#handing-in-a-stage) describes:

```bash
uv run pytest course/part-05.5-calculator/checks
```
