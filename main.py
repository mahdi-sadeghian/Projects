from Student import *

name = input("Enter student name: ")

grades = []

count = int(input("Enter number of grades: "))

for i in range(count):
    grade = float(input("Enter grade: "))
    grades.append(grade)

average = avg(grades)
maximum = max_grade(grades)
minimum = min_grade(grades)
status = check_status(average)

print("\n------ Student Information ------")
print("Student:", name)
print("Avg =", average)
print("Max =", maximum)
print("Min =", minimum)
print("Status =", status)
