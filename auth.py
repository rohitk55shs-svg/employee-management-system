import getpass
from logger import log_action

USERNAME = "rk"
PASSWORD = "1234"


def login():

    print("\n========== Employee Management Login ==========\n")

    attempts = 5

    while attempts > 0:

        username = input("Username : ")
        password = input("Password : ")

        if username == USERNAME and password == PASSWORD:
            print("\nLogin Successful!\n")
            log_action("Login Successful")
            return True

        attempts -= 1

        print(f"\nInvalid Username or Password")
        print(f"Remaining Attempts : {attempts}\n")

        log_action("Login Failed")

    print("\nToo Many Failed Attempts!")
    log_action("Authorization Failed")

    return False