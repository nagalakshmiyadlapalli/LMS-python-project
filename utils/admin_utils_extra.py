from assets.data import LMS

def add_admin():
    print("*" * 40)
    print("ADD ADMIN DETAILS")
    print("*" * 40)

    name = input("Enter admin name: ")
    password = input("Enter password: ")

    admin = {
        "name": name,
        "password": password
    }

    if "ADMINS" not in LMS:
        LMS["ADMINS"] = []

    LMS["ADMINS"].append(admin)
    print(f"\nAdmin '{name}' added successfully!\n")
    # choice = input("Do you want to add one more student? (Y/N): ").lower()
    #     if choice != "y":
    #         status = False

