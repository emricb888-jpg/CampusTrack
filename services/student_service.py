
from database.connection import get_connection


def add_student(student):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students
            (student_number, full_name, email, department, level)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id
        """, (
            "STU-" + str(student.email.split("@")[0]),
            student.full_name,
            student.email,
            student.department,
            student.level
        ))

        student_id = cursor.fetchone()[0]

        connection.commit()

        cursor.close()
        connection.close()

        print("Student added successfully!")

        return student_id

    return None


def get_all_students():
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, student_number, full_name,
                   email, department, level
            FROM students
            ORDER BY id ASC
        """)

        students = cursor.fetchall()

        cursor.close()
        connection.close()

        return students

    return []


def search_student(search_value):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, student_number, full_name,
                   email, department, level
            FROM students
            WHERE student_number ILIKE %s
               OR full_name ILIKE %s
        """, (
            f"%{search_value}%",
            f"%{search_value}%"
        ))

        students = cursor.fetchall()

        cursor.close()
        connection.close()

        return students

    return []
def update_student(student_id, full_name, email, department, level):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE students
            SET full_name = %s,
                email = %s,
                department = %s,
                level = %s
            WHERE id = %s
        """, (
            full_name,
            email,
            department,
            level,
            student_id
        ))

        connection.commit()

        updated = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return updated

    return False
def delete_student(student_id):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM students
            WHERE id = %s
        """, (student_id,))

        connection.commit()

        deleted = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return deleted

    return False