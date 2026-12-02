
from models.course_model import Course
from services.course_service import add_course

print("CAMPUS TRACK - COURSE TEST")
print("==========================")

course = Course(
    course_code="CT-TEST-001",
    course_name="Object-Oriented Programming I",
    department="Computer Science",
    credit_hours=3
)

course_id = add_course(course)

if course_id:
    print("Course registered successfully!")
    print("Course ID:", course_id)
else:
    print("Course registration failed.")
