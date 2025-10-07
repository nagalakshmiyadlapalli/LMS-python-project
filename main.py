"""
This file is the starting file for Innomatics LMS projects
And it contains business logic of LMS.

Authors: tharunkumargoka2020@gmail.com
Copy rights: 2025@Innomatics.
"""
import sys
sys.path.append(r"C:\Users\Administrator\lms")

from assets.data import initialize_data
from commons.login import login
from utils.admin_utils import process_request
from utils.display_utils import (
    display_admin_options,
    display_login_options,
    display_student_options,
    display_teacher_options
)

def main():
    """
    Main function is a startng point for LMS.
    """
    print("="*40)
    print("Welcome to LMS")
    print("="*40)
    # Initializing our data.
    initialize_data()
    status = True
    while status:
        login_status, turn_off, selected = display_login_options()
        if turn_off:
            print("Turning of the software")
            return
        # login_status = login()
        if login_status:
            # initialize_data()
            if selected == "ADMIN":
                while True:
                    choice = display_admin_options()
                    if choice == "logout":
                        break
                    process_request(choice)
            elif selected == "STUDENT":
                while True:
                    result = display_student_options()
                    if result == "logout":
                        break #break
            elif selected == "TEACHER":
                while True:
                    result = display_teacher_options()
                    if result == "logout":
                        break #break        
            # status = True
            # while status :
            #     login_status, turn_off, selected = display_login_options()
            #     if turn_off:
            #         print("Turning of the software")
            #         status = False
        else:
            print("Unsuccessful Login.Exiting LMS. Please try again.")

if __name__ == "__main__":
    main()