
from services.course_service import get_all_courses

print("CAMPUS TRACK - VIEW COURSES")
print("===========================")

courses = get_all_courses()

if courses:
    for course in courses:
        print("Course ID:", course[0])
        print("Course Code:", course[1])
        print("Course Name:", course[2])
        print("Department:", course[3])
        print("Credit Hours:", course[4])
        print("---------------------------")
else:
    print("No courses found.")
