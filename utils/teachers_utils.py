from assets.data import LMS
from utils.display_utils import display_branch_details

def add_teacher():
    print("*" * 40)
    print("ADD TEACHER DETAILS")
    print("*" * 40)

    branch = display_branch_details()
    name = input("Enter teacher name: ")
    password = input("Enter password: ")
    teacher_id = input("Enter teacher ID: ")

    teacher = {
        "name": name,
        "password": password,
        "dept": branch,
        "teacher_id": teacher_id
    }

    # Append to LMS
    if "TEACHERS" not in LMS:
        LMS["TEACHERS"] = []
    LMS["TEACHERS"].append(teacher)

    print(f"\nTeacher {name} added successfully!\n")
    # choice = input("Do you want to add one more student? (Y/N): ").lower()
    #     if choice != "y":
    #         status = False
