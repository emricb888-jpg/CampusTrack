from services.student_service import get_all_students

print("CAMPUS TRACK - VIEW STUDENTS")
print("============================")

students = get_all_students()

if students:
    for student in students:
        print("Student ID:", student[0])
        print("Student Number:", student[1])
        print("Full Name:", student[2])
        print("Email:", student[3])
        print("Department:", student[4])
        print("Level:", student[5])
        print("----------------------------")
else:
    print("No students found.")