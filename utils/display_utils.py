from commons.login import login
from assets.data import LMS
# from utils.student_utils import add_student
from config import (
    DEPTS,
    YEARS,
    SEMS,
    BOOKS
)
#from utils.student_utils import add_student
def display_admin_options():
    from utils.student_utils import add_student
    from utils.teachers_utils import add_teacher
    from utils.book_utils import add_book
    from utils.admin_utils_extra import add_admin
    from utils.admin_delete_utils import delete_student, delete_teacher

    status = True
    while(status):
        print("ADMIN MENU")
        print("\n1.Adding Student\n2.Adding a Book\n3.Adding a Teacher\n4.Adding Admin\n5.Deleting student\n6.Deleteing teacher\n7.logout\n")
        choice = input("\nPlease enter your choice 1/2/3/4/5/6/7\n")
        if choice == "1":
            add_student()
            show_students()
        elif choice == "2":
            add_book()
            show_books()
        elif choice == "3":
            add_teacher()
            show_teachers()
        elif choice == "4":
            add_admin()
            show_admins()
        elif choice == "5":
            delete_student()
            #show_students()
        elif choice == "6":
            delete_teacher()
            #show_teachers()
        elif choice == "7":
            print("Logging out....")
            status = False
            return "logout"
        else:
            print("Invalid input")
        
def display_login_options():
    status = True
    turn_off = False
    login_status = None
    selected = None
    while(status):
        print("\n")
        print("who are you? select anyone below")
        print("\n")
        print("1.ADMIN\n2.STUDENT\n3.TEACHER\n4.TURNOFF")
        print("\n")
        choice = input("Please enter your choice 1/2/3/4/")
        if choice == "1":
            login_status = login("ADMIN")
            selected = "ADMIN"
            status = False
        elif choice == "2":
           login_status = login("STUDENT")
           selected = "STUDENT"
           status = False
        elif choice == "3":
            login_status = login("TEACHER")
            selected = "TEACHER"
            status = False
        elif choice == "4":
            print("Turn off")
            status = False
            turn_off = True
        else:
            print("Invalid input")
    return (login_status,turn_off,selected)

def display_student_options():
    status = True
    branch = None
    year = None
    sem = None

    while status:
        print("STUDENT MENU")
        print("1.Branch")
        print("2.Year")
        print("3.Sem")
        print("4.Books available")
        print("5.logout")
        choice = input("Please enter your choice 1/2/3/4/5: ")

        if choice == "1":
            branch = display_branch_details()
        elif choice == "2":
            year = display_year_details()
        elif choice == "3":
            sem = display_sem_details()
        elif choice == "4":
            if branch and year and sem:
                display_book_details(branch, year, sem)
            else:
                print("Please select branch, year, and sem first.")
        elif choice == "5":
            print("Logging out....")
            status = False
            return "logout"
        else:
            print("Invalid input")
    

def display_teacher_options():
    status = True
    branch = None
    year = None
    sem = None

    while status:
        print("TEACHER MENU")
        print("1.Branch")
        print("2.Year")
        print("3.Sem")
        print("4.Available Books")
        print("5.logout")
        choice = input("\nPlease enter your choice 1/2/3/4/5: \n")

        if choice == "1":
            branch = display_branch_details()
        elif choice == "2":
            year = display_year_details()
        elif choice == "3":
            sem = display_sem_details()
        elif choice == "4":
            if branch and year and sem:
                display_book_details(branch, year, sem)
            else:
                print("Please select branch, year, and sem first.")
        elif choice == "5":
            print("Logging out....")
            status = False
            return "logout"
        else:
            print("Invalid input")

    
def display_branch_details():
    status = True
    while(status):
        s_no = 1
        print("DEPARTMENT DETAILS")
        for dept in DEPTS:
            print(f"{s_no}.{dept}")
            s_no +=1
        # choice = input("Select any branch:")
        # if choice == 1:
        #     return DEPTS[0]
        # elif choice == 2:
        #     return DEPTS[1]
        # elif choice == 3:
        #     return DEPTS[2]
        status = True
        while status:
            choice = input("Select any branch:")
            try:
                choice = int(choice)
                break   #status = False
            except:
                print("invalid choice .Please enter numbers only")
        #choice = int(choice)
        if choice in range(1,len(DEPTS)+1):
            return DEPTS[choice-1]
def display_year_details():
    status = True
    while(status):
        s_no = 1
        print("YEAR DETAILS")
        for years in YEARS:
            print(f"{s_no}.{years}")
            s_no +=1
        choice = input("Select any year:")
        # if choice == 1:
        #     return DEPTS[0]
        # elif choice == 2:
        #     return DEPTS[1]
        # elif choice == 3:
        #     return DEPTS[2]
        status = True
        while status:
            try:
                choice = int(choice)
                break
            except:
                print("invalid choice .Please enter numbers only")
        #choice = int(choice)
        if choice in range(1,len(YEARS)+1):
            return int(YEARS[choice-1].split("-")[0])

        # if choice in range(1,len(YEARS)+1):
        #     return YEARS[choice-1]

def display_sem_details():
    status = True
    while(status):
        s_no = 1
        print("SEM DETAILS")
        for sem in SEMS:
            print(f"{s_no}.{sem}")
            s_no +=1
        choice = input("Select any sem:")
        # if choice == 1:
        #     return DEPTS[0]
        # elif choice == 2:
        #     return DEPTS[1]
        # elif choice == 3:
        #     return DEPTS[2]
        status  = True
        while status:
            try:
                choice = int(choice)
                break
            except:
                print("invalid choice .Please enter numbers only")
        #choice = int(choice)
        if choice in range(1,len(SEMS)+1):
            return int(SEMS[choice-1].split("-")[0])

        # if choice in range(1,len(SEMS)+1):
        #     return SEMS[choice-1]

def display_book_details(branch, year, sem):
    """
    Display books only for the selected branch, year, and sem
    """
    print("="*50)
    print("AVAILABLE BOOKS")
    print("="*50)

    books = LMS.get("BOOKS", [])
    books_found = False

    for book in books:
        if book.get("branch") == branch and book.get("year") == year and book.get("sem") == sem:
            status = "Available" if book.get("available", True) else "Not Available"
            print(f"Branch: {branch} | Year: {year} | Sem: {sem} | Title: {book['title']} | Status: {status}")
            books_found = True

    if not books_found:
        print(f"Branch: {branch} | Year: {year} | Sem: {sem} → No books found")
    print("="*50)

def show_students():
    from assets.data import LMS
    print("\n=== STUDENTS LIST ===")
    for dept, years in LMS["STUDENTS"].items():
        for year, sems in years.items():
            for sem, students in sems.items():
                for student in students:
                    print(f"Dept: {dept} | Year: {year} | Sem: {sem} | Name: {student['name']}")
    print("====================\n")

def show_teachers():
    from assets.data import LMS
    print("\n=== TEACHERS LIST ===")
    for teacher in LMS["TEACHERS"]:
        print(f"Name: {teacher['name']}")
    print("====================\n")

def show_admins():
    from assets.data import LMS
    print("\n=== ADMINS LIST ===")
    for admin in LMS["ADMINS"]:
        print(f"Name: {admin['name']}")
    print("==================\n")

def show_books():
    from assets.data import LMS
    print("\n=== BOOKS LIST ===")
    for book in LMS["BOOKS"]:
        status = "Available" if book.get("available", True) else "Not Available"
        print(f"Branch: {book['branch']} | Year: {book['year']} | Sem: {book['sem']} | Title: {book['title']} | Status: {status}")
    print("==================\n")
