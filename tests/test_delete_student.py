from services.student_service import delete_student

print("CAMPUS TRACK - DELETE STUDENT")
print("==============================")

student_id = int(input("Enter Student ID to delete: "))

confirmation = input("Are you sure you want to delete this student? (yes/no): ")

if confirmation.lower() == "yes":
    result = delete_student(student_id)

    if result:
        print("Student deleted successfully!")
    else:
        print("Student not found or deletion failed.")
else:
    print("Deletion cancelled.")