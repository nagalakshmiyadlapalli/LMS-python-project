
from assets.data import LMS

# ---------------- ADMIN ----------------
def check_admin(credentials):
    admin = credentials[0]
    name = credentials[1]
    password = credentials[2]
    return admin["name"] == name and admin["password"] == password

def admin_login():
    print("\nWelcome to admin login\n")
    name = input("Enter your name: ")
    password = input("Enter your password: ")

    all_admins = list(zip(LMS["ADMINS"], [name]*len(LMS["ADMINS"]), [password]*len(LMS["ADMINS"])))
    output = list(filter(check_admin, all_admins))

    if output:
        print("*****ADMIN login successful*****")
        return True
    else:
        print("Admin login unsuccessful")
        return False

# ---------------- STUDENT ----------------
def check_student(credentials):
    student = credentials[0]
    name = credentials[1]
    password = credentials[2]
    return student["name"] == name and student["password"] == password

def student_login():
    print("\nWelcome to student login\n")
    name = input("Enter your name: ")
    password = input("Enter your password: ")

    all_students_list = []
    for dept in LMS["STUDENTS"]:
        for year in LMS["STUDENTS"][dept]:
            for sem in LMS["STUDENTS"][dept][year]:
                for student in LMS["STUDENTS"][dept][year][sem]:
                    all_students_list.append(student)

    all_student = list(zip(all_students_list, [name]*len(all_students_list), [password]*len(all_students_list)))
    output = list(filter(check_student, all_student))

    if output:
        print("Student login successful")
        return True
    else:
        print("Student login unsuccessful")
        return False

# ---------------- TEACHER ----------------
def check_teacher(credentials):
    teacher = credentials[0]
    name = credentials[1]
    password = credentials[2]
    return teacher["name"] == name and teacher["password"] == password

def teacher_login():
    print("\nWelcome to teacher login\n")
    name = input("Enter your name: ")
    password = input("Enter your password: ")

    all_teacher = list(zip(LMS["TEACHERS"], [name]*len(LMS["TEACHERS"]), [password]*len(LMS["TEACHERS"])))
    output = list(filter(check_teacher, all_teacher))

    if output:
        print("Teacher login successful")
        return True
    else:
        print("Teacher login unsuccessful")
        return False

# ---------------- MAIN LOGIN ----------------
def login(type_of_login):
    if type_of_login == "ADMIN":
        return admin_login()
    elif type_of_login == "STUDENT":
        return student_login()
    elif type_of_login == "TEACHER":
        return teacher_login()
