from services.student_service import update_student

print("CAMPUS TRACK - UPDATE STUDENT")
print("=============================")

student_id = int(input("Enter Student ID: "))
full_name = input("Enter new full name: ")
email = input("Enter new email: ")
department = input("Enter new department: ")
level = input("Enter new level: ")

result = update_student(
    student_id,
    full_name,
    email,
    department,
    level
)

if result:
    print("Student updated successfully!")
else:
    print("Student not found or update failed.")