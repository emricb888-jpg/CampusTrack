
from database.connection import get_connection


def create_tables():
    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        # STUDENTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id SERIAL PRIMARY KEY,
                student_number VARCHAR(30) UNIQUE NOT NULL,
                full_name VARCHAR(150) NOT NULL,
                email VARCHAR(150) UNIQUE,
                department VARCHAR(100),
                level VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # COURSES TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id SERIAL PRIMARY KEY,
                course_code VARCHAR(30) UNIQUE NOT NULL,
                course_name VARCHAR(150) NOT NULL,
                department VARCHAR(100),
                credit_hours INTEGER DEFAULT 3,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # DEPARTMENTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS departments (
                id SERIAL PRIMARY KEY,
                department_code VARCHAR(30) UNIQUE NOT NULL,
                department_name VARCHAR(150) NOT NULL,
                faculty VARCHAR(150),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # RESULTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id SERIAL PRIMARY KEY,

                student_id INTEGER NOT NULL
                    REFERENCES students(id),

                course_id INTEGER NOT NULL
                    REFERENCES courses(id),

                academic_year VARCHAR(20) NOT NULL,

                semester VARCHAR(30) NOT NULL,

                ca_score NUMERIC(5,2) NOT NULL
                    CHECK (ca_score >= 0 AND ca_score <= 40),

                exam_score NUMERIC(5,2) NOT NULL
                    CHECK (exam_score >= 0 AND exam_score <= 60),

                total_score NUMERIC(5,2) NOT NULL
                    CHECK (total_score >= 0 AND total_score <= 100),

                grade VARCHAR(2) NOT NULL,

                remark VARCHAR(50) NOT NULL,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                UNIQUE (student_id, course_id, academic_year, semester)
            )
        """)

        connection.commit()

        print("Students table created successfully!")
        print("Courses table created successfully!")
        print("Departments table created successfully!")
        print("Results table created successfully!")

        cursor.close()
        connection.close()

    else:
        print("Database connection failed. Tables were not created.")


if __name__ == "__main__":
    create_tables()
