# Week 1 Study Notes — Control Flow

My notes from Module 2 of Python Fundamentals. Last week our programs only ran
top-to-bottom, line by line. **Control flow** lets us change that order so the
program can make decisions and repeat work.

---

## 1. If Statements (Conditionals)

Conditional statements run a block of code *only if* a condition is `True`.

```python
if age >= 18:
    print("You are an adult.")
elif age >= 13:
    print("You are a teenager.")
else:
    print("You are a child.")
```

- `if` and `elif` lines **end with a colon** `:`. So does `else:`.
- The body of each branch must be **indented** — indentation is how Python
  knows which lines belong to the branch. Wrong indentation = error or wrong
  output.
- Only the **first** matching branch runs; the rest are skipped.

**Comparison operators:** `==` (equal), `!=` (not equal), `<`, `>`, `<=`, `>=`

**Logical operators:**
- `and` — both sides must be True
- `or` — at least one side must be True
- `not` — flips True/False

---

## 2. Loops

Loops repeat work without copying and pasting.

**For loop** — repeat once per item in a collection:

```python
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
```

**range()** — generate a sequence of numbers. Python **counts from 0**:

```python
for number in range(3):
    print(number)     # prints 0, 1, 2  (stops BEFORE 3)
```

**While loop** — repeat as long as a condition stays True:

```python
while count > 0:
    print(count)
    count = count - 1     # must change, or the loop never ends
```

> ⚠️ **Infinite loop:** if nothing inside the loop ever makes the condition
> False, it runs forever. If you start one by accident, stop the program, fix
> the code, and run again.

---

## 3. Data Structures

| Structure   | Brackets | Ordered? | Changeable? | Looked up by |
|-------------|----------|----------|-------------|--------------|
| List        | `[ ]`    | Yes      | Yes         | index (0, 1, 2…) |
| Tuple       | `( )`    | Yes      | **No** (immutable) | index |
| Dictionary  | `{ }`    | Yes\*    | Yes         | **key** |

- **Indexing starts at 0**, so `my_list[0]` is the first item.
- **Tuples are immutable** — once created, their values can't be changed.
- **Dictionaries** are made of **key : value pairs**, e.g.
  `{"name": "Jordan", "years": 3}`.

\*Modern Python keeps dictionary insertion order.

---

## 4. Turtle Graphics

`turtle` is a module that moves a pen around a screen to draw shapes — a fun
way to practice loops and sequencing.

- `pip` stands for **"pip installs packages"** (the tool used to install
  modules).
- Common commands: `forward()`, `backward()`, `left()`, `right()`.
- `penup()` lets the turtle **move without drawing**; `pendown()` resumes
  drawing.
- A loop is handy for repeating shapes (like the sides of a square or the
  circles in a traffic light).

---

## Learning objectives (from the syllabus)

By the end of this module I can:
- Determine and recognize Python data structures
- Create, execute, and understand loops
- Create, execute, and understand conditional statements
- Understand and apply Python's control flow
