from file_handler import load_data, save_data
from logger import log_action

# Add Employee
def add_employee():
    employees = load_data()

    emp_id = input("Enter Employee ID : ")

    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee ID already exists!")
            return

    employee = {
        "id": emp_id,
        "name": input("Enter Name : "),
        "age": int(input("Enter Age : ")),
        "gender": input("Enter Gender : "),
        "department": input("Enter Department : "),
        "designation": input("Enter Designation : "),
        "email": input("Enter Email : "),
        "phone": input("Enter Phone : "),
        "salary": float(input("Enter Salary : ")),
        "address": input("Enter Address : "),
        "joining_date": input("Enter Joining Date (DD-MM-YYYY) : ")
    }

    employees.append(employee)
    save_data(employees)
    log_action(f"Employee Added : {employee['name']}")

    print("\nEmployee Added Successfully!")

# View Employees
def view_employees():
    employees = load_data()

    if not employees:
        print("\nNo Employee Found!")
        return

    print("\n========== Employee List ==========")

    for emp in employees:
        print(f"""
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
------------------------------------------
""")

# Search Employee
def search_employee():
    employees = load_data()

    keyword = input("Enter Employee ID or Name : ").lower()

    found = False

    for emp in employees:
        if emp["id"].lower() == keyword or emp["name"].lower() == keyword:
            found = True

            print("\nEmployee Found\n")

            for key, value in emp.items():
                print(f"{key.title()} : {value}")

    if not found:
        print("Employee Not Found!")

# Update Employee
def update_employee():
    employees = load_data()

    emp_id = input("Enter Employee ID : ")

    for emp in employees:
        if emp["id"] == emp_id:

            print("\nLeave blank if no change.\n")

            name = input(f"Name ({emp['name']}) : ")
            department = input(f"Department ({emp['department']}) : ")
            designation = input(f"Designation ({emp['designation']}) : ")
            email = input(f"Email ({emp['email']}) : ")
            phone = input(f"Phone ({emp['phone']}) : ")
            salary = input(f"Salary ({emp['salary']}) : ")

            if name:
                emp["name"] = name

            if department:
                emp["department"] = department

            if designation:
                emp["designation"] = designation

            if email:
                emp["email"] = email

            if phone:
                emp["phone"] = phone

            if salary:
                emp["salary"] = float(salary)

            save_data(employees)
            log_action(f"Employee Updated : {emp['id']}")

            print("\nEmployee Updated Successfully!")
            return

    print("Employee Not Found!")

# Delete Employee
def delete_employee():
    employees = load_data()

    emp_id = input("Enter Employee ID : ")

    for emp in employees:
        if emp["id"] == emp_id:

            choice = input("Are you sure? (Y/N): ").upper()

            if choice == "Y":
                employees.remove(emp)
                save_data(employees)
                log_action(f"Employee Deleted : {emp_id}")
                print("Employee Deleted Successfully!")
            else:
                print("Delete Cancelled!")

            return

    print("Employee Not Found!")