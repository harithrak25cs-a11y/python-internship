name = input("Enter student name: ")
marks = int(input("Enter marks (0-100): "))

if marks >= 90:
    grade = "O (Outstanding)"
elif marks >= 75:
    grade = "A"
elif marks >= 50:
    grade = "B (Pass)"
else:
    grade = "Fail"

print(f"{name} scored {marks} -> Grade: {grade}")
