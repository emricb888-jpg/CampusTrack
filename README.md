# CampusTrack – Student Information and Results Management System

## 1. Project Overview

CampusTrack is a desktop-based Student Information and Results Management System developed using Python, PyQt6 and PostgreSQL.

The system is designed to help educational institutions manage student records, academic courses, departments and examination results through a simple graphical user interface.

The application demonstrates Object-Oriented Programming (OOP) concepts, database integration and graphical user interface development.

## 2. Project Objectives

The main objectives of CampusTrack are to:

- Register and manage student information.
- Create and manage academic courses.
- Manage academic departments.
- Record and manage student examination results.
- Calculate total scores, grades and academic remarks automatically.
- Store and retrieve information using PostgreSQL.
- Demonstrate the application of Object-Oriented Programming principles.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| PyQt6 | Graphical User Interface |
| PostgreSQL 17 | Database management |
| psycopg2-binary | PostgreSQL connection |
| python-dotenv | Environment variable management |
| PyCharm | Development environment |
| GitHub | Source code management |

## 4. Main System Modules

### Dashboard
Displays an overview of the system, including student, course, department and result statistics.

### Student Management
Allows users to register, view, search, update and delete student records.

### Course Management
Allows users to add, view, search, update and delete academic courses.

### Department Management
Allows users to register, view, search, update and delete academic departments.

### Results Management
Allows users to record and manage student academic results.

The system automatically calculates:
- Continuous Assessment (CA): 40 marks.
- Examination: 60 marks.
- Total Score: 100 marks.
- Grade.
- Academic Remark.

## 5. Grading System

| Total Score | Grade | Remark |
|---|---|---|
| 80–100 | A | Excellent |
| 70–79 | B | Very Good |
| 60–69 | C | Good |
| 50–59 | D | Pass |
| 0–49 | F | Fail |

## 6. Database Structure

CampusTrack uses PostgreSQL and contains four main database tables:

1. **students** – stores student information.
2. **courses** – stores academic course information.
3. **departments** – stores department information.
4. **results** – stores student academic results and links students to courses.

The Results table uses foreign keys to connect academic results with the relevant student and course records.

## 7. Object-Oriented Programming Concepts

The project demonstrates the following OOP concepts:

### Classes and Objects
The system uses Python classes such as Student, Course, Department and Result to represent the main entities.

### Encapsulation
Private attributes and properties are used to control access to object data.

### Inheritance
The Student, Course, Department and Result classes inherit from the BaseModel parent class.

### Polymorphism
The model classes implement their own versions of the `get_details()` method.

### Abstraction
The BaseModel class uses an abstract method to establish a common structure for its child classes.

## 8. Project Folder Structure

```text
CampusTrack_New/
│
├── database/
│   ├── connection.py
│   └── setup_database.py
│
├── models/
│   ├── base_model.py
│   ├── student_model.py
│   ├── course_model.py
│   ├── department_model.py
│   └── result_model.py
│
├── services/
│   ├── student_service.py
│   ├── course_service.py
│   ├── department_service.py
│   └── result_service.py
│
├── gui/
│   └── dashboard.py
│
├── tests/
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## 9. Installation and Setup

### Requirements

Before running CampusTrack, install:

- Python 3.13
- PostgreSQL 17
- PyCharm or another Python development environment

### Step 1: Install Dependencies

Open the terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

### Step 2: Configure the Database

Create a PostgreSQL database and a database user.

Configure the `.env` file with your database credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=campustrack_fresh_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Replace the example database credentials with your own.

**Security:** Never upload your `.env` file or database password to GitHub.

### Step 3: Create Database Tables

Run:

```bash
python database/setup_database.py
```

### Step 4: Launch CampusTrack

Run:

```bash
python main.py
```

The CampusTrack graphical application should open.

## 10. Application Features

- Graphical desktop interface.
- PostgreSQL database integration.
- Student record management.
- Course record management.
- Department record management.
- Student results management.
- Automatic score and grade calculation.
- Search functionality.
- Record updating and deletion.
- Database relationships through primary and foreign keys.

## 11. Project Author

**Project Name:** CampusTrack

**Course:** PROG211 – Object-Oriented Programming 1

**Institution:** Limkokwing University of Creative Technology

**Project Type:** Student Information and Results Management System

## 12. Conclusion

CampusTrack demonstrates how Python Object-Oriented Programming, PyQt6 and PostgreSQL can be combined to develop a desktop-based academic management application.

The system provides a central platform for managing student information, academic courses, departments and examination results while demonstrating important programming concepts and database integration.