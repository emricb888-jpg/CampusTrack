
from models.department_model import Department
from services.department_service import add_department

print("CAMPUS TRACK - DEPARTMENT TEST")
print("==============================")

department = Department(
    department_code="CS-001",
    department_name="Computer Science",
    faculty="Faculty of Information Technology"
)

department_id = add_department(department)

if department_id:
    print("Department registered successfully!")
    print("Department ID:", department_id)
else:
    print("Department registration failed.")
