
from services.course_service import delete_course

print("CAMPUS TRACK - DELETE COURSE")
print("============================")

course_id = 1

confirmation = input(
    "Are you sure you want to delete this course? (yes/no): "
)

if confirmation.lower() == "yes":
    result = delete_course(course_id)

    if result:
        print("Course deleted successfully!")
    else:
        print("Course deletion failed.")
else:
    print("Course deletion cancelled.")
