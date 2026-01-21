import math
from datetime import datetime, date

# one global variable (as per requirement)
tax_rate = 0.10


def menu():
    print("\n*** Welcome To Employee Management System ***")
    print("1. Add New Employee")
    print("2. Update Employee Details")
    print("3. Delete Employee Record")
    print("4. View All Employees")
    print("5. Search Employee")
    print("6. Add Ratings to Employee")
    print("7. Generate Salary Slip")
    print("8. Exit")


def now():
    return datetime.now()


def get_int(msg):
    while True:
        x = input(msg).strip()
        try:
            return int(x)
        except ValueError:
            print("Enter a valid integer.")


def get_float(msg):
    while True:
        x = input(msg).strip()
        try:
            return float(x)
        except ValueError:
            print("Enter a valid number.")


def get_role(msg):
    roles = ["developer", "manager"]
    while True:
        r = input(msg).strip().lower()
        if r in roles:
            return r
        print("Only Developer / Manager allowed.")


def get_date(msg):
    start_date = date(2019, 4, 29)
    end_date = date.today()

    while True:
        s = input(msg).strip()
        try:
            d = datetime.strptime(s, "%Y-%m-%d").date()
            if d < start_date or d > end_date:
                print(f"Date must be between {start_date} and {end_date}")
                continue
            return d
        except ValueError:
            print("Invalid format. Use YYYY-MM-DD.")


def tenure(join_date):
    """returns (years, days)"""
    days = (date.today() - join_date).days
    return days // 365, days % 365


def get_ratings():
    ratings = []
    while True:
        s = input("Enter rating (0-5) or done: ").strip().lower()
        if s == "done":
            return ratings

        try:
            val = int(s)
            if val < 0 or val > 5:
                print("Rating should be between 0 and 5.")
                continue
            ratings.append(val)
        except ValueError:
            print("Enter rating as integer 0 to 5.")


def round2(x):
    # small rounding using math (requirement)
    return math.ceil(x * 100) / 100.0


# salary related functions
def gross_monthly(base, allowances):
    return base + allowances


def annual_ctc(gross_m, bonus):
    return gross_m * 12 + bonus


def tax_amount(amount):
    return amount * tax_rate


def net_monthly(gross_m, monthly_tax, deductions):
    return gross_m - monthly_tax - deductions


def avg_payout(employees):
    # comprehension requirement
    if not employees:
        return 0.0

    gross_list = [
        gross_monthly(e.get("base_salary_monthly", 0.0), e.get("allowances_monthly", 0.0))
        for e in employees
    ]
    return round2(sum(gross_list) / len(gross_list))
    
def contact_digits(msg):
    while True:
        s = input(msg).strip()
        # only digits + exactly 10
        if s.isdigit() and len(s) == 10:
            return int(s)
        print("Contact must be exactly 10 digits (numbers only).")


def non_negative_float(msg):
    while True:
        x = input(msg).strip()
        try:
            val = float(x)
            if val < 0:
                print("Value can't be negative.")
                continue
            return val
        except ValueError:
            print("Enter a valid number.")

