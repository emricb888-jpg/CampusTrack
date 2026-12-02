
from services.department_service import get_all_departments

print("CAMPUS TRACK - VIEW DEPARTMENTS")
print("================================")

departments = get_all_departments()

if departments:
    for department in departments:
        print("Department ID:", department[0])
        print("Department Code:", department[1])
        print("Department Name:", department[2])
        print("Faculty:", department[3])
        print("------------------------------")
else:
    print("No departments found.")

