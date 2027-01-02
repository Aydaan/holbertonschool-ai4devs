#!/usr/bin/python3
"""Find and print a student's grade."""


def find_grade(grades, student_name):
    return grades.get(student_name, "Student not found")


def print_grade(grades, student_name):
    result = find_grade(grades, student_name)
    print(student_name, "received", result)


student_grades = {
    "Aysel": 92,
    "Murad": 85,
    "Nigar": 78
}

print_grade(student_grades, "Aysel")
print_grade(student_grades, "Orkhan")
