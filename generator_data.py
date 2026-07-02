from file_handler import load_data


# Generator Function
def employee_generator():
    employees = load_data()

    for employee in employees:
        yield employee


# Read Employees Using Generator
def read_employee_generator():

    employees = employee_generator()

    print("\n========== Employee Records (Generator) ==========\n")

    count = 0

    for emp in employees:
        count += 1

        print(f"""
Employee No. : {count}

ID            : {emp['id']}
Name          : {emp['name']}
Age           : {emp['age']}
Gender        : {emp['gender']}
Department    : {emp['department']}
Designation   : {emp['designation']}
Email         : {emp['email']}
Phone         : {emp['phone']}
Salary        : {emp['salary']}
Address       : {emp['address']}
Joining Date  : {emp['joining_date']}

-----------------------------------------------
""")

    if count == 0:
        print("No Employee Records Found!")