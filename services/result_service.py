
from database.connection import get_connection


def add_result(result):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO results (
                student_id,
                course_id,
                academic_year,
                semester,
                ca_score,
                exam_score,
                total_score,
                grade,
                remark
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING id
        """, (
            result.student_id,
            result.course_id,
            result.academic_year,
            result.semester,
            result.ca_score,
            result.exam_score,
            result.total_score,
            result.grade,
            result.remark
        ))

        result_id = cursor.fetchone()[0]

        connection.commit()
        cursor.close()
        connection.close()

        print("Result added successfully!")
        return result_id

    return None


def get_all_results():
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                r.id,
                s.student_number,
                s.full_name,
                c.course_code,
                c.course_name,
                r.academic_year,
                r.semester,
                r.ca_score,
                r.exam_score,
                r.total_score,
                r.grade,
                r.remark
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN courses c ON r.course_id = c.id
            ORDER BY r.id ASC
        """)

        results = cursor.fetchall()

        cursor.close()
        connection.close()

        return results

    return []


def search_result(search_value):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                r.id,
                s.student_number,
                s.full_name,
                c.course_code,
                c.course_name,
                r.academic_year,
                r.semester,
                r.ca_score,
                r.exam_score,
                r.total_score,
                r.grade,
                r.remark
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN courses c ON r.course_id = c.id
            WHERE s.student_number ILIKE %s
               OR s.full_name ILIKE %s
               OR c.course_code ILIKE %s
               OR c.course_name ILIKE %s
            ORDER BY r.id ASC
        """, (
            f"%{search_value}%",
            f"%{search_value}%",
            f"%{search_value}%",
            f"%{search_value}%"
        ))

        results = cursor.fetchall()

        cursor.close()
        connection.close()

        return results

    return []


def update_result(
    result_id,
    student_id,
    course_id,
    academic_year,
    semester,
    ca_score,
    exam_score,
    total_score,
    grade,
    remark
):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE results
            SET student_id = %s,
                course_id = %s,
                academic_year = %s,
                semester = %s,
                ca_score = %s,
                exam_score = %s,
                total_score = %s,
                grade = %s,
                remark = %s
            WHERE id = %s
        """, (
            student_id,
            course_id,
            academic_year,
            semester,
            ca_score,
            exam_score,
            total_score,
            grade,
            remark,
            result_id
        ))

        connection.commit()
        updated = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return updated

    return False


def delete_result(result_id):
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM results
            WHERE id = %s
        """, (result_id,))

        connection.commit()
        deleted = cursor.rowcount > 0

        cursor.close()
        connection.close()

        return deleted

    return False
