
from services.course_service import search_course

print("CAMPUS TRACK - SEARCH COURSE")
print("============================")

search_value = input("Enter course code or course name: ")

courses = search_course(search_value)

if courses:
    for course in courses:
        print("Course ID:", course[0])
        print("Course Code:", course[1])
        print("Course Name:", course[2])
        print("Department:", course[3])
        print("Credit Hours:", course[4])
        print("----------------------------")
else:
    print("No matching course found.")
