from assets.data import LMS
from utils.display_utils import display_branch_details, display_year_details, display_sem_details

def add_book():
    print("*" * 40)
    print("ADD BOOK DETAILS")
    print("*" * 40)

    branch = display_branch_details()
    year = display_year_details()
    sem = display_sem_details()
    title = input("Enter book title: ")

    book = {
        "title": title,
        "branch": branch,
        "year": year,
        "sem": sem,
        "available": True
    }

    if "BOOKS" not in LMS:
        LMS["BOOKS"] = []

    LMS["BOOKS"].append(book)
    print(f"\nBook '{title}' added successfully!\n")
        # choice = input("Do you want to add one more student? (Y/N): ").lower()
        #     if choice != "y":
        #         status = False

