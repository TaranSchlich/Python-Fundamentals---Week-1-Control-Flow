"""
GB885 - Assignment 1: FirstChoice Bank Employee Bonuses
=======================================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Business case
-------------
At FirstChoice Bank, customers can rate tellers after an interaction. Tellers
receive an annual bonus based on their average customer rating for the year.
Working as the bank's data analyst, this program helps management determine
teller bonuses.

This is a script version of the assignment originally completed as a Google
Colab notebook:
https://colab.research.google.com/drive/1ZG4lISHO50RBP6XjgCJ8eIVJpeSyQ7I_

The program progresses through four stages, each demonstrating a Week 1 concept:
    1. Calculate a single teller's bonus from user input (exact ratings)
    2. Update the logic to handle a ranged rating structure
    3. Store all five South Street Branch tellers in a list of dictionaries
    4. Use a for loop to calculate every teller's bonus at once
"""


# ---------------------------------------------------------------------------
# Stage 1 & 2: Single-teller bonus from user input (ranged structure)
# ---------------------------------------------------------------------------
def single_teller_bonus():
    """Collect one teller's details and report their bonus.

    Uses the UPDATED ranged bonus structure:
        4.5 - 5.0   -> 17%
        4.0 - 4.49  -> 10%
        3.0 - 3.99  -> 5%
        1.5 - 2.99  -> 2%
        below 1.5   -> 0%
    """
    # Collect teller details from the user
    teller_name = str(input("Enter teller name: "))
    teller_customer_rating = float(input("Enter teller average customer rating from 1-5: "))
    teller_salary = float(input("Enter teller salary: "))
    teller_bonus = 0  # initialized at zero, updated by the rating below

    # Determine the bonus using the ranged rating structure
    if teller_customer_rating >= 4.5 and teller_customer_rating <= 5:
        teller_bonus = teller_salary * 0.17
    elif teller_customer_rating >= 4 and teller_customer_rating < 4.5:
        teller_bonus = teller_salary * 0.10
    elif teller_customer_rating >= 3 and teller_customer_rating < 4:
        teller_bonus = teller_salary * 0.05
    elif teller_customer_rating >= 1.5 and teller_customer_rating < 3:
        teller_bonus = teller_salary * 0.02
    else:
        teller_bonus = teller_salary * 0

    print(teller_name, "has a bonus of", teller_bonus)


# ---------------------------------------------------------------------------
# Stage 3: All five South Street Branch tellers (list of dictionaries)
# ---------------------------------------------------------------------------
employees = [
    {'name': 'Alice',   'rating': 4.88, 'salary': 67000},
    {'name': 'Bob',     'rating': 4.2,  'salary': 52300},
    {'name': 'Charlie', 'rating': 3.26, 'salary': 46000},
    {'name': 'David',   'rating': 2.33, 'salary': 45200},
    {'name': 'Eve',     'rating': 1.06, 'salary': 35100},
]


# ---------------------------------------------------------------------------
# Stage 4: Calculate every teller's bonus with a for loop
# ---------------------------------------------------------------------------
def calculate_all_bonuses(employee_list):
    """Loop over every teller, calculate their bonus, and print a report.

    The calculated bonus is also stored back into each teller's dictionary
    under the 'bonus' key, so the records carry their bonus going forward.
    """
    for bonus_calculation in employee_list:
        teller_customer_rating = bonus_calculation['rating']
        teller_salary = bonus_calculation['salary']

        # Apply the ranged bonus structure to this teller
        if teller_customer_rating >= 4.5 and teller_customer_rating <= 5:
            teller_bonus = teller_salary * 0.17
        elif teller_customer_rating >= 4 and teller_customer_rating < 4.5:
            teller_bonus = teller_salary * 0.10
        elif teller_customer_rating >= 3 and teller_customer_rating < 4:
            teller_bonus = teller_salary * 0.05
        elif teller_customer_rating >= 1.5 and teller_customer_rating < 3:
            teller_bonus = teller_salary * 0.02
        else:
            teller_bonus = teller_salary * 0

        # Store the bonus on the record, then print the teller's name and bonus
        bonus_calculation['bonus'] = teller_bonus
        print(f"{bonus_calculation['name']} has a bonus of {bonus_calculation['bonus']}.")


if __name__ == "__main__":
    # Stage 4 runs without prompts so the output is reproducible.
    # (Stage 1's single_teller_bonus() is interactive; call it to try your own input.)
    print("South Street Branch - Teller Bonuses")
    print("====================================")
    calculate_all_bonuses(employees)
