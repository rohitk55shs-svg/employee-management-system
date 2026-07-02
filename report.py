from file_handler import load_data


def salary_report():
    employees = load_data()

    if not employees:
        print("\nNo Employee Data Found!")
        return

    salaries = [emp["salary"] for emp in employees]

    total_salary = sum(salaries)
    average_salary = total_salary / len(salaries)
    highest_salary = max(salaries)
    lowest_salary = min(salaries)

    highest_employee = [
        emp for emp in employees if emp["salary"] == highest_salary
    ]

    lowest_employee = [
        emp for emp in employees if emp["salary"] == lowest_salary
    ]

    print("\n========== Salary Report ==========")
    print(f"Total Employees : {len(employees)}")
    print(f"Total Salary    : ₹{total_salary:.2f}")
    print(f"Average Salary  : ₹{average_salary:.2f}")
    print(f"Highest Salary  : ₹{highest_salary:.2f}")
    print(f"Lowest Salary   : ₹{lowest_salary:.2f}")

    print("\n----- Highest Paid Employee(s) -----")
    for emp in highest_employee:
        print(f"{emp['name']} ({emp['department']}) - ₹{emp['salary']}")

    print("\n----- Lowest Paid Employee(s) -----")
    for emp in lowest_employee:
        print(f"{emp['name']} ({emp['department']}) - ₹{emp['salary']}")

    print("\n----- Employees Above ₹50000 -----")
    found = False
    for emp in employees:
        if emp["salary"] > 50000:
            found = True
            print(f"{emp['name']} - ₹{emp['salary']}")

    if not found:
        print("No Employee Found")

    print("\n----- Employees Below ₹30000 -----")
    found = False
    for emp in employees:
        if emp["salary"] < 30000:
            found = True
            print(f"{emp['name']} - ₹{emp['salary']}")

    if not found:
        print("No Employee Found")