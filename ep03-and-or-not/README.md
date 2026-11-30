# Episode 3: and, or, not, Combining Conditions

Code for Episode 3 of **Python, Visually** on the Code & Curious channel. In Episode 2 every `if` asked a single question. Here we learn to ask several at once, and see what Python does behind the scenes when it checks them.

## What's in this folder

| File | What it's about |
|---|---|
| `01_and.py` | `and`, plus why it beats an `if` inside an `if` |
| `02_or.py` | `or`, and why both sides being True still counts |
| `03_not.py` | `not`, the simple flip |
| `04_combining.py` | Mixing them in one condition |
| `05_precedence.py` | Which one Python works out first, and why brackets help |
| `06_short_circuit.py` | How Python stops early, and how that avoids a crash |
| `07_chained_comparisons.py` | Writing `13 <= age <= 19` like in maths |
| `08_common_mistake.py` | The `== "red" or "blue"` bug and how to fix it |
| `09_truthy_falsy.py` | Values that act like True or False |
| `leap_year.py` | The mini project from the video |
| `challenge.py` | Your challenge: the theme park ride |

## Running the code

Open a terminal in this folder and type:

```bash
python leap_year.py      # Windows
python3 leap_year.py     # Mac / Linux
```

Swap in any other file name to run that one.

## The ideas behind this episode

`and` is strict. The whole thing is True only when both sides are True, a bit like a door with two locks. `or` is relaxed. One True side is enough, like a house with two doors. In Python `or` is also happy when both sides are True, which is called an inclusive or. `not` just flips True to False and back.

When you mix them, Python does `not` first, then `and`, then `or`. That's easy to forget, so brackets are your friend. They always go first and they make the code easier to read.

Python is lazy in a useful way. If the left side of an `and` is False, it doesn't bother with the right side, and if the left side of an `or` is True, it stops there too. This is short-circuit evaluation, and it's why `x != 0 and 10 / x > 2` never crashes.

These three words aren't only a Python thing. Your processor is built from logic gates called AND, OR and NOT, made of transistors. Put enough of them together and you can add numbers and run every app on your phone. The maths behind it is Boolean algebra, after George Boole.

Watch out for `colour == "red" or "blue"`. It's always True, because `"blue"` on its own is truthy. Any non-empty text or non-zero number acts like True, while `0`, `""` and `None` act like False.

The leap year rule is a nice test of everything at once: divisible by 4 and not by 100, or divisible by 400.

## Up next

Episode 4: loops, or how to make Python repeat things.
