
from database.connection import get_connection

print("================================")
print("CAMPUS TRACK DATABASE TEST")
print("================================")

connection = get_connection()

if connection:
    cursor = connection.cursor()

    cursor.execute("SELECT current_database(), current_user")

    result = cursor.fetchone()

    print("Database Name:", result[0])
    print("Database User:", result[1])
    print("CONNECTION TEST: SUCCESSFUL")

    cursor.close()
    connection.close()
else:
    print("CONNECTION TEST: FAILED")
