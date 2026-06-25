"""
Week 1 - Control Flow: If Statements
====================================

Conditional statements let a program choose *which* lines to run based on
whether a condition is True or False. This is the foundation of control flow.

Key ideas demonstrated below:
  - if / elif / else
  - comparison operators (==, !=, <, >, <=, >=)
  - logical operators (and, or, not)
  - why indentation matters in Python
"""


def check_age(age):
    """Return a message describing the age category.

    Demonstrates a basic if / else branch. Only ONE branch runs.
    """
    if age >= 18:
        return "You are an adult."
    else:
        return "You are a minor."


def jacket_advice(temperature):
    """Decide what to wear based on temperature using if / elif / else.

    The interpreter checks each condition top-to-bottom and runs the first
    branch whose condition is True, then skips the rest.
    """
    if temperature < 50:
        return "Wear a jacket today."
    elif temperature < 70:
        return "A light sweater should be fine."
    else:
        return "No jacket needed."


def can_have_dessert(weeknight, chores_done):
    """Kids can only have dessert on weekends AFTER chores are done.

    Demonstrates the logical operator `and`: BOTH sides must be True.
    (This mirrors the Module 2 dessert example.)
    """
    if weeknight == False and chores_done == True:
        return "You can have dessert!"
    else:
        return "No dessert for you!"


if __name__ == "__main__":
    # Run a few examples so the output is visible when the file is executed.
    print("--- Age check ---")
    print(check_age(20))   # You are an adult.
    print(check_age(15))   # You are a minor.

    print("\n--- Jacket advice ---")
    print(jacket_advice(40))   # Wear a jacket today.
    print(jacket_advice(65))   # A light sweater should be fine.
    print(jacket_advice(80))   # No jacket needed.

    print("\n--- Dessert decision ---")
    # weeknight = False means it's the weekend, chores are done -> dessert!
    print(can_have_dessert(weeknight=False, chores_done=True))
    print(can_have_dessert(weeknight=True, chores_done=True))
