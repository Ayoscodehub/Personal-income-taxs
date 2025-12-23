#!/usr/bin/env python3
"""
Compute U.S. federal personal income tax for 2009 brackets.

Filing status codes:
 0 - single filer
 1 - married filing jointly or qualifying widow(er)
 2 - married filing separately
 3 - head of household
"""

RATES = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

# Upper bounds for the taxable income for each bracket (5 thresholds for 6 brackets).
BRACKETS = {
    0: [8350, 33950, 82250, 171550, 372950],   # single
    1: [16700, 67900, 137050, 208850, 372950], # married filing jointly
    2: [8350, 33950, 68525, 104425, 186475],   # married filing separately
    3: [11950, 45500, 117450, 190200, 372950], # head of household
}


def compute_tax(status: int, income: float) -> float:
    if status not in BRACKETS:
        raise ValueError("Invalid filing status.")
    if income <= 0:
        return 0.0

    thresholds = BRACKETS[status]
    tax = 0.0
    lower = 0.0

    # For each bracket except the last (which is unbounded above)
    for i, upper in enumerate(thresholds):
        if income > upper:
            taxable = upper - lower
            tax += taxable * RATES[i]
            lower = upper
        else:
            taxable = max(0.0, income - lower)
            tax += taxable * RATES[i]
            return tax

    # If income exceeds the last threshold, tax the remainder at the last rate
    taxable = income - lower
    tax += taxable * RATES[-1]
    return tax


def prompt_status() -> int:
    prompt = (
        "Enter filing status (0-single, 1-married filing jointly or qualifying widow(er),\n"
        "                     2-married filing separately, 3-head of household): "
    )
    while True:
        try:
            s = input(prompt).strip()
            status = int(s)
            if status in BRACKETS:
                return status
        except ValueError:
            pass
        print("Invalid status. Please enter 0, 1, 2, or 3.")


def prompt_income() -> float:
    while True:
        try:
            s = input("Enter the taxable income: ").strip()
            income = float(s)
            if income < 0:
                print("Income cannot be negative. Try again.")
                continue
            return income
        except ValueError:
            print("Invalid income. Enter a numeric value (e.g., 10000 or 10000.50).")


def main():
    status = prompt_status()
    income = prompt_income()
    tax = compute_tax(status, income)
    print(f"Tax is: ${tax:,.2f}")


if __name__ == "__main__":
    main()