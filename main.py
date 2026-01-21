from services import (
    menu, get_int, non_negative_float, get_role, get_date, get_ratings,
    now, avg_payout, contact_digits
)
from models import Employee, Manager, Developer

employees = []


def build_employee(profile, ratings):
    r = profile.get("role")
    if r == "manager":
        return Manager(profile, ratings)
    if r == "developer":
        return Developer(profile, ratings)
    return Employee(profile, ratings)


def find_by_id(emp_id):
    # filter + lambda requirement
    res = list(filter(lambda e: e.get("emp_id") == emp_id, employees))
    return res[0] if res else None


def add_employee():
    emp_id = get_int("Enter Employee ID: ")
    if find_by_id(emp_id):
        print("Employee already exists.")
        return

    name = input("Enter Name: ").strip()
    role = get_role("Enter Role (developer/manager): ")
    join_date = get_date("Enter Joining Date (YYYY-MM-DD): ")

    base = non_negative_float("Enter Base Salary (monthly): ")
    allow =non_negative_float("Enter Allowances (monthly): ")
    ded = non_negative_float("Enter Deductions (monthly): ")

    dept = input("Enter Department: ").strip()
    contact = contact_digits("Enter Contact: ")

    ratings = get_ratings()

    profile = {
        "emp_id": emp_id,
        "name": name,
        "role": role,
        "join_date": join_date,
        "base_salary_monthly": base,
        "allowances_monthly": allow,
        "deduction_monthly": ded,
        "department": dept,
        "contact": contact
    }

    employees.append(build_employee(profile, ratings))
    print("Employee added.")


def update_employee():
    if not employees:
        print("No employee records.")
        return

    emp_id = get_int("Enter Employee ID to update: ")
    emp = find_by_id(emp_id)

    if not emp:
        print("Employee not found.")
        return

    print("\nUpdating:", emp)
    print("What do you want to update?")
    print("1. Name")
    print("2. Role")
    print("3. Join Date")
    print("4. Department")
    print("5. Contact")
    print("6. Salary Details (Base/Allowances/Deductions)")
    print("7. Cancel")

    choice = get_int("Enter option (1-7): ")

    if choice == 1:
        name = input("Enter new name: ").strip()
        emp.update_profile(name=name)
        print("Name updated.")

    elif choice == 2:
        role = get_role("Enter new role (developer/manager): ")
        emp.update_profile(role=role)

        # rebuild object type if role changed
        idx_list = [i for i, e in enumerate(employees) if e.get("emp_id") == emp_id]
        if idx_list:
            employees[idx_list[0]] = build_employee(emp.profile, emp.ratings)

        print("Role updated.")

    elif choice == 3:
        jd = get_date("Enter new joining date (YYYY-MM-DD): ")
        emp.update_profile(join_date=jd)
        print("Joining date updated.")

    elif choice == 4:
        dept = input("Enter new department: ").strip()
        emp.update_profile(department=dept)
        print("Department updated.")

    elif choice == 5:
        contact = contact_digits("Enter new contact number: ")
        emp.update_profile(contact=contact)
        print("Contact updated.")

    elif choice == 6:
        print("\nSalary Update Menu")
        print("1. Base Salary")
        print("2. Allowances")
        print("3. Deductions")
        print("4. Cancel")

        ch2 = get_int("Enter option (1-4): ")

        if ch2 == 1:
            base = non_negative_float("Enter new base salary (monthly): ")
            emp.update_profile(base_salary_monthly=base)
            print("Base salary updated.")

        elif ch2 == 2:
            allow = non_negative_float("Enter new allowances (monthly): ")
            emp.update_profile(allowances_monthly=allow)
            print("Allowances updated.")

        elif ch2 == 3:
            ded = non_negative_float("Enter new deductions (monthly): ")
            emp.update_profile(deduction_monthly=ded)
            print("Deductions updated.")

        else:
            print("Cancelled salary update.")

    else:
        print("Update cancelled.")


def delete_employee():
    if not employees:
        print("No employee records.")
        return

    emp_id = get_int("Enter Employee ID to delete: ")
    emp = find_by_id(emp_id)
    if not emp:
        print("Employee not found.")
        return

    ans = input(f"Delete {emp.get('name')}? (yes/no): ").strip().lower()
    if ans == "yes":
        employees.remove(emp)
        print("Deleted.")
    else:
        print("Cancelled.")


def view_all():
    if not employees:
        print("No employee records.")
        return

    print("\n*** Employees ***")

    # map + lambda requirement
    lines = list(map(lambda emp: f"{emp.get('emp_id')} | {emp.get('name')} | {emp.get('role')} | {emp.get('department')}", employees))
    for line in lines:
        print(line)

    # average payout uses profiles
    profiles = [emp.profile for emp in employees]
    print("\nAverage Gross Monthly Payout:", avg_payout(profiles))


def search_employee():
    if not employees:
        print("No employee records.")
        return

    num = input("Enter Employee ID or Name: ").strip().lower()

    results = list(filter(
        lambda e: str(e.get("emp_id")) == num or e.get("name", "").lower() == num,
        employees
    ))

    if not results:
        print("Employee not found.")
        return

    for emp in results:
        print(emp)


def add_ratings():
    if not employees:
        print("No employee records.")
        return

    emp_id = get_int("Enter Employee ID: ")
    emp = find_by_id(emp_id)
    if not emp:
        print("Employee not found.")
        return

    r = get_ratings()
    emp.add_ratings(r)
    print("Ratings updated. Avg rating:", emp.avg_rating())


def salary_slip():
    if not employees:
        print("No employee records.")
        return

    emp_id = get_int("Enter Employee ID: ")
    emp = find_by_id(emp_id)
    if not emp:
        print("Employee not found.")
        return

    bd = emp.breakdown()
    ts = now()

    print("\n========== SALARY SLIP ==========")
    print("Generated:", ts.strftime("%Y-%m-%d %H:%M:%S"))
    print("ID       :", emp.get("emp_id"))
    print("Name     :", emp.get("name"))
    print("Role     :", emp.get("role"))
    print("Dept     :", emp.get("department"))
    print("Tenure   :", f"{bd['tenure_years']} years {bd['tenure_days']} days")
    print("---------------------------------")
    print("Base Salary (Monthly)   :", f"{emp.get('base_salary_monthly'):.2f}")
    print("Allowances (Monthly)    :", f"{emp.get('allowances_monthly'):.2f}")
    print("Gross Salary (Monthly)  :", f"{bd['gross_monthly']:.2f}")
    print("Deductions (Monthly)    :", f"{emp.get('deduction_monthly'):.2f}")
    print("Avg Rating              :", f"{bd['avg_rating']:.2f}")
    print("Annual Bonus            :", f"{bd['annual_bonus']:.2f}")
    print("Annual CTC              :", f"{bd['annual_ctc']:.2f}")
    print("Annual Tax              :", f"{bd['annual_tax']:.2f}")
    print("Net Salary (Monthly)    :", f"{bd['net_monthly']:.2f}")
    print("=================================\n")


def main():
    while True:
        menu()
        ch = get_int("Enter choice (1-8): ")

        if ch == 1:
            add_employee()
        elif ch == 2:
            update_employee()
        elif ch == 3:
            delete_employee()
        elif ch == 4:
            view_all()
        elif ch == 5:
            search_employee()
        elif ch == 6:
            add_ratings()
        elif ch == 7:
            salary_slip()
        elif ch == 8:
            print("Thank you.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
