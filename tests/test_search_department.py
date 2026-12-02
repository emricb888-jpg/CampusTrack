
from services.department_service import search_department

print("CAMPUS TRACK - SEARCH DEPARTMENT")
print("================================")

search_value = input("Enter department code or name: ")

departments = search_department(search_value)

if departments:
    for department in departments:
        print("Department ID:", department[0])
        print("Department Code:", department[1])
        print("Department Name:", department[2])
        print("Faculty:", department[3])
        print("------------------------------")
else:
    print("No matching department found.")
