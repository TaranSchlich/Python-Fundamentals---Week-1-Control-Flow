# Python Fundamentals — Week 1: Control Flow

Week 1 coursework from a Python Fundamentals course, covering **control flow**:
conditional statements, loops, core data structures, and turtle graphics —
capped by a graded business-case assignment that calculates bank-teller bonuses.

Each file is a small, self-contained, runnable program that demonstrates one
concept, documented with comments and clear variable names.

## Repository contents

| File | Topic | What it demonstrates |
|------|-------|----------------------|
| [`01_if_statements.py`](01_if_statements.py) | Conditionals | `if` / `elif` / `else`, comparison & logical operators |
| [`02_loops.py`](02_loops.py) | Loops | `for` loops, `range()`, `while` loops, accumulators |
| [`03_data_structures.py`](03_data_structures.py) | Data structures | lists, tuples (immutable), dictionaries |
| [`04_turtle_drawing.py`](04_turtle_drawing.py) | Turtle graphics | movement, `penup`/`pendown`, looping shapes |
| [`05_assignment1_employee_bonuses.py`](05_assignment1_employee_bonuses.py) | **Graded assignment** | FirstChoice Bank teller-bonus calculator (if statements + list of dictionaries + for loop) |
| [`06_discussion_challenge_not_equal.py`](06_discussion_challenge_not_equal.py) | Discussion challenge | compares two numbers using only subtraction (no `=`, `==`, `!=`) |
| [`NOTES.md`](NOTES.md) | Study notes | concept summary for the whole module |

## Featured assignment — FirstChoice Bank Employee Bonuses

The capstone assignment ([`05_assignment1_employee_bonuses.py`](05_assignment1_employee_bonuses.py))
acts as the bank's data analyst: it determines annual teller bonuses from
average customer ratings using a tiered, range-based structure.

| Average Customer Rating | Bonus |
|:------------------------|:-----:|
| 4.5 – 5.0               | 17%   |
| 4.0 up to 4.5           | 10%   |
| 3.0 up to 4.0           | 5%    |
| 1.5 up to 3.0           | 2%    |
| below 1.5               | 0%    |

It stores all five South Street Branch tellers in a **list of dictionaries**
and uses a **for loop** to calculate and report every bonus at once:

```
Alice has a bonus of 11390.0.
Bob has a bonus of 5230.0.
Charlie has a bonus of 2300.0.
David has a bonus of 904.0.
Eve has a bonus of 0.
```

Originally built in Google Colab
([notebook link](https://colab.research.google.com/drive/1ZG4lISHO50RBP6XjgCJ8eIVJpeSyQ7I_)).

## Running the code

All files use only the Python standard library — no installs required.

```bash
python 01_if_statements.py
python 02_loops.py
python 03_data_structures.py
python 05_assignment1_employee_bonuses.py
python 06_discussion_challenge_not_equal.py
```

> **Note:** `04_turtle_drawing.py` opens a graphics window, so it needs a
> desktop environment with a display (it won't run on a headless server).

## Concepts covered

- **Conditional statements** — `if` / `elif` / `else`, ranged conditions
- **Logical & comparison operators** — `and`, `or`, `not`, `==`, `<`, `>=` …
- **Loops** — `for`, `while`, `range()`, and avoiding infinite loops
- **Data structures** — lists, tuples, dictionaries, list of dictionaries, zero-based indexing
- **Turtle graphics** — using loops to draw

## Learning objectives

By the end of this module I can:
- Determine and recognize Python data structures
- Create, execute, and understand loops
- Create, execute, and understand conditional statements
- Understand and apply Python's control flow
