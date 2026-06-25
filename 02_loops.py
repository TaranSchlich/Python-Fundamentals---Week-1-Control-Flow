"""
Week 1 - Control Flow: Loops
============================

Loops let us repeat work without copying and pasting the same lines. Instead
of writing one instruction per item, we describe the pattern once and let the
interpreter repeat it.

Key ideas demonstrated below:
  - for loops over a list ("for fruit in [...]")
  - the range() function and Python counting from 0
  - while loops and the danger of infinite loops
  - accumulating a running total
"""


def print_fruits(fruits):
    """Loop over a list and print each item.

    `for fruit in fruits:` reads as: take each value in the list, one at a
    time, and call it `fruit` inside the loop body.
    """
    for fruit in fruits:
        print(fruit)


def count_up_to(n):
    """Print numbers from 0 up to (but NOT including) n.

    range(3) produces 0, 1, 2 -- it starts at 0 and stops before n.
    """
    for number in range(n):
        print(number)


def sum_numbers(numbers):
    """Add up every number in a list using an accumulator pattern.

    `total` starts at 0 and grows by each value as the loop runs.
    """
    total = 0
    for value in numbers:
        total = total + value
    return total


def countdown(start):
    """A while loop that runs as long as its condition stays True.

    A while loop needs something inside it that eventually makes the
    condition False -- otherwise it becomes an INFINITE loop. Here, `start`
    shrinks by 1 each pass until it reaches 0 and the loop stops.
    """
    while start > 0:
        print(start)
        start = start - 1
    print("Liftoff!")


if __name__ == "__main__":
    print("--- Looping over a list ---")
    print_fruits(["apple", "banana", "cherry"])

    print("\n--- range() counts from 0 ---")
    count_up_to(3)   # 0, 1, 2

    print("\n--- Summing a list ---")
    print(sum_numbers([10, 20, 30]))   # 60

    print("\n--- while loop countdown ---")
    countdown(5)

    # NOTE: An infinite loop looks like this (left commented so it never runs):
    #   x = 0
    #   while x < 5:
    #       print(x)   # x never changes, so this prints 0 forever
