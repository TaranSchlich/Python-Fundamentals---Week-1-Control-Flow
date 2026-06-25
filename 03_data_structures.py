"""
Week 1 - Control Flow: Data Structures
======================================

Data structures hold collections of values. Choosing the right one matters,
because each behaves differently.

Key ideas demonstrated below:
  - lists      -> ordered, changeable (mutable), use square brackets []
  - tuples     -> ordered, UNchangeable (immutable), use parentheses ()
  - dictionaries -> key : value pairs, looked up by key, use braces {}
  - indexing starts at 0
"""


def list_examples():
    """Lists are ordered and mutable -- we can add and change items."""
    vegetables = ["carrot", "celery", "beans"]

    # Indexing starts at 0, so index 2 is the THIRD item.
    print("First item:", vegetables[0])     # carrot
    print("Third item:", vegetables[2])     # beans

    # Lists can grow -- append adds to the end.
    numbers = [1, 2, 3]
    numbers.append(4)
    print("After append:", numbers)         # [1, 2, 3, 4]


def tuple_examples():
    """Tuples are ordered but IMMUTABLE -- they cannot be changed.

    Trying to reassign an element (e.g. my_tuple[0] = 4) raises a TypeError.
    That immutability is the whole point: the data is locked once created.
    """
    coordinates = (1, 2, 3)
    print("Tuple stays the same:", coordinates)   # (1, 2, 3)

    # The line below WOULD raise an error, so it stays commented:
    #   coordinates[0] = 4   # TypeError: 'tuple' object does not support item assignment


def dictionary_examples():
    """Dictionaries store key : value pairs and are looked up by key."""
    employee = {
        "name": "Jordan",
        "department": "Sales",
        "years": 3,
    }

    # Look values up by their key, not by a numeric index.
    print("Name:", employee["name"])              # Jordan
    print("Department:", employee["department"])  # Sales

    # Add or update a pair just by assigning to a key.
    employee["years"] = 4
    print("Updated record:", employee)


if __name__ == "__main__":
    print("--- Lists ---")
    list_examples()

    print("\n--- Tuples ---")
    tuple_examples()

    print("\n--- Dictionaries ---")
    dictionary_examples()
