"""
Week 1 - Discussion Coding Challenge: "Not Equal To"
====================================================

Challenge
---------
Suppose the operator `!=` does not exist in Python. Write a program that uses
SUBTRACTION to compare any two numbers and prints whether or not they are
equal. Do not use `=`, `==`, or `!=` anywhere in the program.

The idea
--------
If you subtract two numbers and the result is 0, the numbers are equal.
Any other result (positive or negative) means they are different.

Python treats the number 0 as "falsy" and every other number as "truthy",
so we can put the difference straight into an `if` statement -- no comparison
operator needed:

    if first - second:   # True when the difference is NOT zero
        ...not equal...
    else:                # runs only when the difference IS zero
        ...equal...

Notice this program never uses `=`, `==`, or `!=`. The two numbers are passed
in as function arguments instead of being assigned with `=`.
"""


def compare_numbers(first, second):
    """Print whether two numbers are equal, using only subtraction."""
    if first - second:
        print(f"{first} and {second} are NOT equal.")
    else:
        print(f"{first} and {second} are equal.")


if __name__ == "__main__":
    compare_numbers(7, 7)     # equal      -> difference is 0
    compare_numbers(10, 4)    # not equal  -> difference is 6
    compare_numbers(4, 10)    # not equal  -> difference is -6 (still truthy)

    # Interactive version (also avoids `=` by feeding input straight in):
    #   compare_numbers(int(input("First number: ")),
    #                   int(input("Second number: ")))
