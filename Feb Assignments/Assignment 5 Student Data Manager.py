# Student Data Manager

def assign_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# Dictionary to store student data
students = {}

# Taking input for 5 students
for i in range(1, 6):
    name = input(f"Enter name of student {i}: ").strip().title()
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks


# Finding topper
topper = max(students, key=students.get)

# Calculating class average
average = sum(students.values()) / len(students)


# Printing Results
print("\n===== Student Report =====")

for name, marks in students.items():
    grade = assign_grade(marks)
    print(f"{name} - Marks: {marks}, Grade: {grade}")

print("\nTopper:", topper, "with", students[topper], "marks")
print("Class Average:", round(average, 2))