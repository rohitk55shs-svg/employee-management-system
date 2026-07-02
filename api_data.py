import requests
from file_handler import load_data, save_data
from logger import log_action

URL = "https://randomuser.me/api/"


def fetch_random_employee():
    try:
        response = requests.get(URL)

        if response.status_code != 200:
            print("API Error!")
            return

        data = response.json()["results"][0]

        employees = load_data()

        emp_id = input("Enter Employee ID : ")

        for emp in employees:
            if emp["id"] == emp_id:
                print("Employee ID already exists!")
                return

        employee = {
            "id": emp_id,
            "name": f"{data['name']['first']} {data['name']['last']}",
            "age": data["dob"]["age"],
            "gender": data["gender"],
            "department": input("Enter Department : "),
            "designation": input("Enter Designation : "),
            "email": data["email"],
            "phone": data["phone"],
            "salary": float(input("Enter Salary : ")),
            "address": f"{data['location']['city']}, {data['location']['country']}",
            "joining_date": input("Enter Joining Date (DD-MM-YYYY) : ")
        }

        employees.append(employee)
        save_data(employees)

        log_action(f"Employee Added From API : {employee['name']}")

        print("\nEmployee Added Successfully From API!")

    except Exception as e:
        print("Error :", e)