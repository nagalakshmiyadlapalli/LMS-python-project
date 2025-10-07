
from config import DEPTS, YEARS, SEMS

LMS = {}  # GLOBAL SCOPE


LMS["ADMINS"] = [{"name": "Naga", "password": "123"}]


LMS["TEACHERS"] = [{"name": "Tharun", "password": "123", "dept": "CSE"}]


LMS["BOOKS"] = [
    {"title": "Python Programming", "branch": "CSE", "year": "1-YEAR", "sem": "1-SEM", "available": True},
    {"title": "c", "branch": "ECE", "year": "1-YEAR", "sem": "1-SEM", "available": True},
    {"title": "java", "branch": "MECH", "year": "1-YEAR", "sem": "1-SEM", "available": True},
    {"title": "Data Structures", "branch": "CIVIL", "year": "1-YEAR", "sem": "1-SEM", "available": True},
    {"title": "c", "branch": "CSE", "year": "1-YEAR", "sem": "2-SEM", "available": True},
    {"title": "java", "branch": "MECH", "year": "1-YEAR", "sem": "2-SEM", "available": True},
    {"title": "Data Structures", "branch": "EEE", "year": "1-YEAR", "sem": "2-SEM", "available": True},
]

def initialize_data():
   
    LMS["STUDENTS"] = {}
    for dept in DEPTS:
        LMS["STUDENTS"][dept] = {}
        for year in YEARS:
            LMS["STUDENTS"][dept][year] = {}
            for sem in SEMS:
                LMS["STUDENTS"][dept][year][sem] = []

    
    student1 = {"name": "lucky", "password": "123", "branch": "CSE", "year": "2-YEAR"}
    student2 = {"name": "mano", "password": "123", "branch": "CSE", "year": "2-YEAR"}

    
    LMS["STUDENTS"]["CSE"]["2-YEAR"]["1-SEM"].append(student1)
    LMS["STUDENTS"]["CSE"]["2-YEAR"]["1-SEM"].append(student2)
