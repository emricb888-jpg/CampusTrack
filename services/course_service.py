
from database.connection import get_connection


def add_course(course):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO courses
            (course_code, course_name, department, credit_hours)
            VALUES (%s, %s, %s, %s)
            RETURNING id
        """, (
            course.course_code,
            course.course_name,
            course.department,
            course.credit_hours
        ))

        course_id = cursor.fetchone()[0]

        connection.commit()
        cursor.close()
        connection.close()

        print("Course added successfully!")
        return course_id

    return None


def get_all_courses():
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, course_code, course_name,
                   department, credit_hours
            FROM courses
            ORDER BY id ASC
        """)

        courses = cursor.fetchall()

        cursor.close()
        connection.close()

        return courses

    return []


def search_course(search_value):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, course_code, course_name,
                   department, credit_hours
            FROM courses
            WHERE course_code ILIKE %s
               OR course_name ILIKE %s
        """, (
            f"%{search_value}%",
            f"%{search_value}%"
        ))

        courses = cursor.fetchall()

        cursor.close()
        connection.close()

        return courses

    return []


def update_course(course_id, course_code, course_name,
                  department, credit_hours):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE courses
            SET course_code = %s,
                course_name = %s,
                department = %s,
                credit_hours = %s
            WHERE id = %s
        """, (
            course_code,
            course_name,
            department,
            credit_hours,
            course_id
        ))

        connection.commit()
        updated = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return updated

    return False


def delete_course(course_id):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM courses
            WHERE id = %s
        """, (course_id,))

        connection.commit()
        deleted = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return deleted

    return False
