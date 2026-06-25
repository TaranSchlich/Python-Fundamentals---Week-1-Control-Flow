"""
Week 1 - Module Activity: Employee Bonus Calculator
===================================================

Business case
-------------
A company wants to calculate year-end bonuses for its employees. Each employee
has a salary, a performance rating, and a number of years with the company.
The bonus rules combine everything we learned this week -- data structures to
store the employees, loops to process each one, and conditional statements to
decide the bonus.

Bonus rules
-----------
  - Performance rating drives the base bonus percentage:
        "excellent" -> 10% of salary
        "good"      ->  5% of salary
        anything else ->  0%
  - Loyalty boost: employees with 5+ years get an extra 2% of salary.
  - No employee receives a bonus larger than $10,000 (a company cap).

This single script ties together if-statements, loops, and data structures,
which were the four topics covered in Week 1.
"""

# A list of dictionaries -- each dictionary is one employee record.
EMPLOYEES = [
    {"name": "Jordan", "salary": 60000, "rating": "excellent", "years": 6},
    {"name": "Priya",  "salary": 52000, "rating": "good",      "years": 2},
    {"name": "Marcus", "salary": 48000, "rating": "average",   "years": 8},
    {"name": "Ana",    "salary": 90000, "rating": "excellent", "years": 3},
]

BONUS_CAP = 10000   # maximum bonus any single employee can receive


def calculate_bonus(employee):
    """Return the bonus (in dollars) for a single employee dictionary.

    Uses if/elif/else for the rating tier, an `if` for the loyalty boost,
    and a final `if` to enforce the company-wide cap.
    """
    salary = employee["salary"]
    rating = employee["rating"]
    years = employee["years"]

    # Base bonus percentage based on performance rating.
    if rating == "excellent":
        percentage = 0.10
    elif rating == "good":
        percentage = 0.05
    else:
        percentage = 0.0

    # Loyalty boost for long-tenured employees.
    if years >= 5:
        percentage = percentage + 0.02

    bonus = salary * percentage

    # Apply the company cap so no bonus exceeds the maximum.
    if bonus > BONUS_CAP:
        bonus = BONUS_CAP

    return bonus


def run_payroll(employees):
    """Loop over every employee, calculate the bonus, and print a report."""
    total_payout = 0

    print("Year-End Bonus Report")
    print("=====================")
    for employee in employees:
        bonus = calculate_bonus(employee)
        total_payout = total_payout + bonus
        print(f"{employee['name']:<8} -> ${bonus:,.2f}")

    print("---------------------")
    print(f"{'TOTAL':<8} -> ${total_payout:,.2f}")
    return total_payout


if __name__ == "__main__":
    run_payroll(EMPLOYEES)
