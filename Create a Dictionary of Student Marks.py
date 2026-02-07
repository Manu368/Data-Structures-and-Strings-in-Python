student_marks = {
    "Manohar" : 85,
    "Shekhar" : 93,
    "Rakesh" : 95,
    "Umesh" : 96,
    "Manu": 75
}

student_input = input("Enter a student name: ")
if student_input in student_marks:
    print(f"{student_input} is {student_marks[student_input]}")
else:
    print("Student not found.")