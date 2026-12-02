
from services.course_service import update_course

print("CAMPUS TRACK - UPDATE COURSE")
print("============================")

result = update_course(
    course_id=1,
    course_code="CT-TEST-001",
    course_name="Object-Oriented Programming I - Updated",
    department="Computer Science",
    credit_hours=3
)

if result:
    print("Course updated successfully!")
else:
    print("Course update failed.")
