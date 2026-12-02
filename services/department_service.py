
from database.connection import get_connection


def add_department(department):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO departments
            (department_code, department_name, faculty)
            VALUES (%s, %s, %s)
            RETURNING id
        """, (
            department.department_code,
            department.department_name,
            department.faculty
        ))

        department_id = cursor.fetchone()[0]

        connection.commit()
        cursor.close()
        connection.close()

        print("Department added successfully!")
        return department_id

    return None


def get_all_departments():
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, department_code, department_name, faculty
            FROM departments
            ORDER BY id ASC
        """)

        departments = cursor.fetchall()

        cursor.close()
        connection.close()

        return departments

    return []


def search_department(search_value):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, department_code, department_name, faculty
            FROM departments
            WHERE department_code ILIKE %s
               OR department_name ILIKE %s
        """, (
            f"%{search_value}%",
            f"%{search_value}%"
        ))

        departments = cursor.fetchall()

        cursor.close()
        connection.close()

        return departments

    return []


def update_department(department_id, department_code,
                      department_name, faculty):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE departments
            SET department_code = %s,
                department_name = %s,
                faculty = %s
            WHERE id = %s
        """, (
            department_code,
            department_name,
            faculty,
            department_id
        ))

        connection.commit()
        updated = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return updated

    return False


def delete_department(department_id):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM departments
            WHERE id = %s
        """, (department_id,))

        connection.commit()
        deleted = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return deleted

    return False
