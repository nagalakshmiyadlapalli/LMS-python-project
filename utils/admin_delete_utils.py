from utils.display_utils import show_students,show_teachers
def delete_student():
    from assets.data import LMS
    show_students()
    name_to_delete = input("Enter the name of the student to delete: ").strip()

    found = False
    for dept, years in LMS["STUDENTS"].items():
        for year, sems in years.items():
            for sem, students in sems.items():
                for student in students:
                    if student["name"].lower() == name_to_delete.lower():
                        students.remove(student)
                        found = True
                        print(f"✅ Student '{name_to_delete}' deleted successfully!")
                        break

    if not found:
        print(f"❌ Student '{name_to_delete}' not found.")
def delete_teacher():
    from assets.data import LMS
    show_teachers()
    name_to_delete = input("Enter the name of the teacher to delete: ").strip()

    found = False
    for teacher in LMS["TEACHERS"]:
        if teacher["name"].lower() == name_to_delete.lower():
            LMS["TEACHERS"].remove(teacher)
            found = True
            print(f"✅ Teacher '{name_to_delete}' deleted successfully!")
            break

    if not found:
        print(f"❌ Teacher '{name_to_delete}' not found.")
