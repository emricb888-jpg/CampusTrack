from models.student_model import Student


print("CAMPUS TRACK STUDENT TEST")
print("=========================")

student = Student(
    full_name="John Kamara",
    email="john.kamara@example.com",
    department="Computer Science",
    level="Level 200"
)

student_id = student.save()

if student_id:
    print("Student registered successfully!")
    print("Student ID:", student_id)
else:
    print("Student registration failed.")