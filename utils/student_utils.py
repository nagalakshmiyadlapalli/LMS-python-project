from assets.data import LMS
from utils.display_utils import display_branch_details, display_year_details, display_sem_details

def add_student():
    status = True
    while status:
        print("*"*40)
        print("ADD STUDENT DETAILS")
        print("*"*40)

        branch = display_branch_details()
        year = display_year_details()
        sem = display_sem_details()

        name = input("Enter student name: ")
        password = input("Enter password: ")
        rollno = input("Enter roll number: ")
        phoneno = input("Enter phone number: ")
        address = input("Enter address: ")

        student = {
            "name": name,
            "password": password,
            "rollno": rollno,
            "phoneno": phoneno,
            "address": address,
            "branch": branch,
            "year": year,
            "sem": sem,
            "borrowed_books": []
        }

        # Append to LMS
        # Check if LMS["STUDENTS"] is list or dict
        if isinstance(LMS["STUDENTS"], list):
            LMS["STUDENTS"].append(student)
        else:
            # For nested dict structure
            if branch not in LMS["STUDENTS"]:
                LMS["STUDENTS"][branch] = {}
            if year not in LMS["STUDENTS"][branch]:
                LMS["STUDENTS"][branch][year] = {}
            if sem not in LMS["STUDENTS"][branch][year]:
                LMS["STUDENTS"][branch][year][sem] = []

            LMS["STUDENTS"][branch][year][sem].append(student)

        print(f"\nStudent {name} added successfully!\n")
        choice = input("Do you want to add one more student? (Y/N): ").lower()
        if choice != "y":
            status = False
