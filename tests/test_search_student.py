from services.student_service import search_student

print("CAMPUS TRACK - SEARCH STUDENT")
print("=============================")

search_value = input("Enter student name or number: ")

students = search_student(search_value)

if students:
    for student in students:
        print("Student ID:", student[0])
        print("Student Number:", student[1])
        print("Full Name:", student[2])
        print("Email:", student[3])
        print("Department:", student[4])
        print("Level:", student[5])
        print("-----------------------------")
else:
    print("No student found.")