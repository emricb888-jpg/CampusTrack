from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QStackedWidget, QLineEdit, QTableWidget,
    QTableWidgetItem, QFormLayout, QMessageBox, QHeaderView,
    QComboBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from models.student_model import Student
from models.course_model import Course
from models.department_model import Department
from models.result_model import Result

from services.student_service import (
    get_all_students, search_student, update_student, delete_student
)
from services.course_service import (
    add_course, get_all_courses, search_course, update_course, delete_course
)
from services.department_service import (
    add_department, get_all_departments, search_department,
    update_department, delete_department
)
from services.result_service import (
    add_result, get_all_results, search_result, update_result, delete_result
)


class CampusTrackDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CampusTrack - Student Information System")
        self.setMinimumSize(1100, 700)

        self.setStyleSheet("""
            QMainWindow { background-color: #F4F6FA; }
            QLabel { color: #1E293B; }
            QPushButton {
                background-color: #172554; color: white; border: none;
                padding: 10px; border-radius: 6px;
            }
            QPushButton:hover { background-color: #334155; }
            QLineEdit, QComboBox {
                background-color: white; color: #1E293B; padding: 9px;
                border: 1px solid #CBD5E1; border-radius: 5px;
            }
            QTableWidget {
                background-color: white; color: #1E293B;
                border: 1px solid #E2E8F0; gridline-color: #E2E8F0;
            }
            QHeaderView::section {
                background-color: #E2E8F0; color: #1E293B;
                padding: 7px; border: none; font-weight: bold;
            }
        """)
        self.create_dashboard()

    # -------------------- MAIN WINDOW AND NAVIGATION --------------------
    def create_dashboard(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setFixedWidth(240)
        sidebar.setStyleSheet("background-color: #172554;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(15, 25, 15, 15)

        logo = QLabel("CAMPUS TRACK")
        logo.setFont(QFont("Arial", 19, QFont.Weight.Bold))
        logo.setStyleSheet("color: white; padding: 10px;")
        subtitle = QLabel("STUDENT MANAGEMENT")
        subtitle.setStyleSheet("color: #93C5FD; padding: 5px 10px;")
        sidebar_layout.addWidget(logo)
        sidebar_layout.addWidget(subtitle)
        sidebar_layout.addSpacing(30)

        self.pages = QStackedWidget()
        self.dashboard_page = self.create_home_page()
        self.students_page = self.create_students_page()
        self.courses_page = self.create_courses_page()
        self.departments_page = self.create_departments_page()
        self.results_page = self.create_results_page()
        self.settings_page = self.create_placeholder_page(
            "Settings", "CampusTrack application settings."
        )

        for page in (
            self.dashboard_page, self.students_page, self.courses_page,
            self.departments_page, self.results_page, self.settings_page
        ):
            self.pages.addWidget(page)

        menu_items = ["Dashboard", "Students", "Courses", "Departments", "Results", "Settings"]
        for item in menu_items:
            button = QPushButton(item)
            button.setStyleSheet("""
                QPushButton {
                    background-color: transparent; color: #CBD5E1;
                    text-align: left; padding: 13px; font-size: 14px;
                }
                QPushButton:hover { background-color: #334155; color: white; }
            """)
            if item == "Dashboard":
                button.clicked.connect(self.show_dashboard)
            elif item == "Students":
                button.clicked.connect(self.show_students)
            elif item == "Courses":
                button.clicked.connect(self.show_courses)
            elif item == "Departments":
                button.clicked.connect(self.show_departments)
            elif item == "Results":
                button.clicked.connect(self.show_results)
            else:
                button.clicked.connect(lambda checked=False: self.pages.setCurrentWidget(self.settings_page))
            sidebar_layout.addWidget(button)

        sidebar_layout.addStretch()
        footer = QLabel("CampusTrack v1.0")
        footer.setStyleSheet("color: #94A3B8; padding: 10px;")
        sidebar_layout.addWidget(footer)
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages)
        self.update_dashboard_counts()

    def create_home_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(20)

        heading = QLabel("Dashboard Overview")
        heading.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        welcome = QLabel("Welcome to CampusTrack Student Information System")
        welcome.setStyleSheet("color: #64748B; font-size: 14px;")
        layout.addWidget(heading)
        layout.addWidget(welcome)

        cards_layout = QHBoxLayout()
        self.student_count_label = QLabel("0")
        self.course_count_label = QLabel("0")
        self.department_count_label = QLabel("0")
        self.result_count_label = QLabel("0")
        card_values = [
            ("Total Students", self.student_count_label),
            ("Total Courses", self.course_count_label),
            ("Departments", self.department_count_label),
            ("Results Published", self.result_count_label),
        ]
        for title, number_label in card_values:
            card = QFrame()
            card.setStyleSheet(
                "QFrame { background-color: white; border-radius: 12px; "
                "border: 1px solid #E2E8F0; }"
            )
            card_layout = QVBoxLayout(card)
            title_label = QLabel(title)
            title_label.setStyleSheet("color: #64748B;")
            number_label.setFont(QFont("Arial", 23, QFont.Weight.Bold))
            card_layout.addWidget(title_label)
            card_layout.addWidget(number_label)
            cards_layout.addWidget(card)
        layout.addLayout(cards_layout)

        panel = QFrame()
        panel.setStyleSheet(
            "QFrame { background-color: white; border-radius: 12px; "
            "border: 1px solid #E2E8F0; }"
        )
        panel_layout = QVBoxLayout(panel)
        panel_title = QLabel("Welcome to CampusTrack")
        panel_title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        panel_text = QLabel(
            "Manage student records, courses, departments and academic results "
            "from one central system."
        )
        panel_text.setStyleSheet("color: #64748B; font-size: 14px;")
        panel_text.setWordWrap(True)
        panel_layout.addWidget(panel_title)
        panel_layout.addWidget(panel_text)
        layout.addWidget(panel)
        layout.addStretch()
        return page

    def create_placeholder_page(self, title, message):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 25, 30, 25)
        heading = QLabel(title)
        heading.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        description = QLabel(message)
        description.setStyleSheet("color: #64748B; font-size: 14px;")
        description.setWordWrap(True)
        layout.addWidget(heading)
        layout.addWidget(description)
        layout.addStretch()
        return page

    # -------------------- REUSABLE TABLE HELPERS --------------------
    def configure_table(self, table, headers):
        table.setColumnCount(len(headers))
        table.setHorizontalHeaderLabels(headers)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

    def fill_table(self, table, records):
        table.setRowCount(0)
        for record in records:
            row = table.rowCount()
            table.insertRow(row)
            for column, value in enumerate(record):
                table.setItem(
                    row, column,
                    QTableWidgetItem("" if value is None else str(value))
                )

    def selected_id(self, table, title):
        row = table.currentRow()
        if row < 0 or table.item(row, 0) is None:
            QMessageBox.warning(
                self, "No Selection",
                f"Please select a {title} from the table first."
            )
            return None
        return int(table.item(row, 0).text())

    # -------------------- STUDENTS --------------------
    def create_students_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(15)

        heading = QLabel("Student Management")
        heading.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        description = QLabel(
            "Register, view, search, update and delete student records."
        )
        description.setStyleSheet("color: #64748B;")
        layout.addWidget(heading)
        layout.addWidget(description)

        form_frame = self.create_form_frame()
        form_layout = QFormLayout(form_frame)
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter student's full name")
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter student's email")
        self.department_input = QLineEdit()
        self.department_input.setPlaceholderText("Enter department")
        self.level_input = QLineEdit()
        self.level_input.setPlaceholderText("Example: Level 200")
        form_layout.addRow("Full Name:", self.name_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Department:", self.department_input)
        form_layout.addRow("Level:", self.level_input)
        layout.addWidget(form_frame)

        buttons = QHBoxLayout()
        for text, handler in [
            ("Register Student", self.add_student_record),
            ("Update Selected", self.update_student_record),
            ("Delete Selected", self.delete_student_record),
            ("Clear Form", self.clear_student_form),
        ]:
            button = QPushButton(text)
            button.clicked.connect(handler)
            buttons.addWidget(button)
        layout.addLayout(buttons)

        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by student name or student number"
        )
        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_student_records)
        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.load_students)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        layout.addLayout(search_layout)

        self.student_table = QTableWidget()
        self.configure_table(
            self.student_table,
            ["ID", "Student Number", "Full Name", "Email", "Department", "Level"]
        )
        self.student_table.itemSelectionChanged.connect(self.select_student_row)
        layout.addWidget(self.student_table)
        self.load_students()
        return page

    def load_students(self):
        self.fill_table(self.student_table, get_all_students())
        self.update_dashboard_counts()

    def add_student_record(self):
        values = [
            self.name_input.text().strip(),
            self.email_input.text().strip(),
            self.department_input.text().strip(),
            self.level_input.text().strip()
        ]
        if not all(values):
            QMessageBox.warning(
                self, "Missing Information",
                "Please complete all student fields."
            )
            return
        try:
            student = Student(
                full_name=values[0], email=values[1],
                department=values[2], level=values[3]
            )
            if student.save():
                QMessageBox.information(
                    self, "Success", "Student registered successfully."
                )
                self.clear_student_form()
                self.load_students()
            else:
                QMessageBox.warning(
                    self, "Registration Failed",
                    "The student could not be registered."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not register student.\n\n{error}"
            )

    def search_student_records(self):
        value = self.search_input.text().strip()
        self.fill_table(
            self.student_table,
            search_student(value) if value else get_all_students()
        )

    def select_student_row(self):
        row = self.student_table.currentRow()
        if row < 0:
            return
        self.name_input.setText(self.cell_text(self.student_table, row, 2))
        self.email_input.setText(self.cell_text(self.student_table, row, 3))
        self.department_input.setText(self.cell_text(self.student_table, row, 4))
        self.level_input.setText(self.cell_text(self.student_table, row, 5))

    def update_student_record(self):
        record_id = self.selected_id(self.student_table, "student")
        if record_id is None:
            return
        values = [
            self.name_input.text().strip(),
            self.email_input.text().strip(),
            self.department_input.text().strip(),
            self.level_input.text().strip()
        ]
        if not all(values):
            QMessageBox.warning(
                self, "Missing Information",
                "Please complete all student fields."
            )
            return
        try:
            if update_student(record_id, *values):
                QMessageBox.information(
                    self, "Success", "Student updated successfully."
                )
                self.clear_student_form()
                self.load_students()
            else:
                QMessageBox.warning(
                    self, "Update Failed", "The student could not be updated."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not update student.\n\n{error}"
            )

    def delete_student_record(self):
        record_id = self.selected_id(self.student_table, "student")
        if record_id is None:
            return
        answer = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete this student?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if answer == QMessageBox.StandardButton.Yes:
            try:
                if delete_student(record_id):
                    QMessageBox.information(
                        self, "Success", "Student deleted successfully."
                    )
                    self.clear_student_form()
                    self.load_students()
                else:
                    QMessageBox.warning(
                        self, "Deletion Failed",
                        "The student could not be deleted."
                    )
            except Exception as error:
                QMessageBox.critical(
                    self, "Database Error",
                    f"Could not delete student.\n\n{error}"
                )

    def clear_student_form(self):
        for field in (
            self.name_input, self.email_input, self.department_input,
            self.level_input, self.search_input
        ):
            field.clear()
        self.student_table.clearSelection()

    # -------------------- COURSES --------------------
    def create_courses_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(15)

        heading = QLabel("Course Management")
        heading.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        description = QLabel(
            "Register, view, search, update and delete course records."
        )
        description.setStyleSheet("color: #64748B;")
        layout.addWidget(heading)
        layout.addWidget(description)

        form_frame = self.create_form_frame()
        form_layout = QFormLayout(form_frame)
        self.course_code_input = QLineEdit()
        self.course_code_input.setPlaceholderText("Example: PROG211")
        self.course_name_input = QLineEdit()
        self.course_name_input.setPlaceholderText("Enter course name")
        self.course_department_input = QLineEdit()
        self.course_department_input.setPlaceholderText("Enter department")
        self.credit_hours_input = QLineEdit("3")
        self.credit_hours_input.setPlaceholderText("Example: 3")
        form_layout.addRow("Course Code:", self.course_code_input)
        form_layout.addRow("Course Name:", self.course_name_input)
        form_layout.addRow("Department:", self.course_department_input)
        form_layout.addRow("Credit Hours:", self.credit_hours_input)
        layout.addWidget(form_frame)

        buttons = QHBoxLayout()
        for text, handler in [
            ("Add Course", self.add_course_record),
            ("Update Selected", self.update_course_record),
            ("Delete Selected", self.delete_course_record),
            ("Clear Form", self.clear_course_form),
        ]:
            button = QPushButton(text)
            button.clicked.connect(handler)
            buttons.addWidget(button)
        layout.addLayout(buttons)

        search_layout = QHBoxLayout()
        self.course_search_input = QLineEdit()
        self.course_search_input.setPlaceholderText(
            "Search by course code or course name"
        )
        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_course_records)
        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.load_courses)
        search_layout.addWidget(self.course_search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        layout.addLayout(search_layout)

        self.course_table = QTableWidget()
        self.configure_table(
            self.course_table,
            ["ID", "Course Code", "Course Name", "Department", "Credit Hours"]
        )
        self.course_table.itemSelectionChanged.connect(self.select_course_row)
        layout.addWidget(self.course_table)
        return page

    def load_courses(self):
        self.fill_table(self.course_table, get_all_courses())
        self.update_dashboard_counts()

    def add_course_record(self):
        code = self.course_code_input.text().strip()
        name = self.course_name_input.text().strip()
        department = self.course_department_input.text().strip()
        credits_text = self.credit_hours_input.text().strip()
        if not code or not name or not department or not credits_text:
            QMessageBox.warning(
                self, "Missing Information", "Please complete all course fields."
            )
            return
        try:
            credits = int(credits_text)
            if credits <= 0:
                raise ValueError
        except ValueError:
            QMessageBox.warning(
                self, "Invalid Credit Hours",
                "Credit hours must be a positive whole number."
            )
            return
        try:
            course = Course(
                course_code=code, course_name=name,
                department=department, credit_hours=credits
            )
            if add_course(course):
                QMessageBox.information(
                    self, "Success", "Course added successfully."
                )
                self.clear_course_form()
                self.load_courses()
            else:
                QMessageBox.warning(
                    self, "Add Failed", "The course could not be added."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error", f"Could not add course.\n\n{error}"
            )

    def search_course_records(self):
        value = self.course_search_input.text().strip()
        self.fill_table(
            self.course_table,
            search_course(value) if value else get_all_courses()
        )

    def select_course_row(self):
        row = self.course_table.currentRow()
        if row < 0:
            return
        self.course_code_input.setText(self.cell_text(self.course_table, row, 1))
        self.course_name_input.setText(self.cell_text(self.course_table, row, 2))
        self.course_department_input.setText(self.cell_text(self.course_table, row, 3))
        self.credit_hours_input.setText(self.cell_text(self.course_table, row, 4))

    def update_course_record(self):
        record_id = self.selected_id(self.course_table, "course")
        if record_id is None:
            return
        code = self.course_code_input.text().strip()
        name = self.course_name_input.text().strip()
        department = self.course_department_input.text().strip()
        credits_text = self.credit_hours_input.text().strip()
        if not code or not name or not department or not credits_text:
            QMessageBox.warning(
                self, "Missing Information", "Please complete all course fields."
            )
            return
        try:
            credits = int(credits_text)
            if credits <= 0:
                raise ValueError
        except ValueError:
            QMessageBox.warning(
                self, "Invalid Credit Hours",
                "Credit hours must be a positive whole number."
            )
            return
        try:
            if update_course(record_id, code, name, department, credits):
                QMessageBox.information(
                    self, "Success", "Course updated successfully."
                )
                self.clear_course_form()
                self.load_courses()
            else:
                QMessageBox.warning(
                    self, "Update Failed", "The course could not be updated."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error", f"Could not update course.\n\n{error}"
            )

    def delete_course_record(self):
        record_id = self.selected_id(self.course_table, "course")
        if record_id is None:
            return
        answer = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete this course?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if answer == QMessageBox.StandardButton.Yes:
            try:
                if delete_course(record_id):
                    QMessageBox.information(
                        self, "Success", "Course deleted successfully."
                    )
                    self.clear_course_form()
                    self.load_courses()
                else:
                    QMessageBox.warning(
                        self, "Deletion Failed", "The course could not be deleted."
                    )
            except Exception as error:
                QMessageBox.critical(
                    self, "Database Error", f"Could not delete course.\n\n{error}"
                )

    def clear_course_form(self):
        self.course_code_input.clear()
        self.course_name_input.clear()
        self.course_department_input.clear()
        self.credit_hours_input.setText("3")
        self.course_search_input.clear()
        self.course_table.clearSelection()

    # -------------------- DEPARTMENTS --------------------
    def create_departments_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(15)

        heading = QLabel("Department Management")
        heading.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        description = QLabel(
            "Register, view, search, update and delete department records."
        )
        description.setStyleSheet("color: #64748B;")
        layout.addWidget(heading)
        layout.addWidget(description)

        form_frame = self.create_form_frame()
        form_layout = QFormLayout(form_frame)
        self.department_code_input = QLineEdit()
        self.department_code_input.setPlaceholderText("Example: CS-001")
        self.department_name_input = QLineEdit()
        self.department_name_input.setPlaceholderText("Enter department name")
        self.faculty_input = QLineEdit()
        self.faculty_input.setPlaceholderText("Enter faculty name")
        form_layout.addRow("Department Code:", self.department_code_input)
        form_layout.addRow("Department Name:", self.department_name_input)
        form_layout.addRow("Faculty:", self.faculty_input)
        layout.addWidget(form_frame)

        buttons = QHBoxLayout()
        for text, handler in [
            ("Add Department", self.add_department_record),
            ("Update Selected", self.update_department_record),
            ("Delete Selected", self.delete_department_record),
            ("Clear Form", self.clear_department_form),
        ]:
            button = QPushButton(text)
            button.clicked.connect(handler)
            buttons.addWidget(button)
        layout.addLayout(buttons)

        search_layout = QHBoxLayout()
        self.department_search_input = QLineEdit()
        self.department_search_input.setPlaceholderText(
            "Search by department code or name"
        )
        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_department_records)
        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.load_departments)
        search_layout.addWidget(self.department_search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        layout.addLayout(search_layout)

        self.department_table = QTableWidget()
        self.configure_table(
            self.department_table,
            ["ID", "Department Code", "Department Name", "Faculty"]
        )
        self.department_table.itemSelectionChanged.connect(
            self.select_department_row
        )
        layout.addWidget(self.department_table)
        return page

    def load_departments(self):
        self.fill_table(self.department_table, get_all_departments())
        self.update_dashboard_counts()

    def add_department_record(self):
        code = self.department_code_input.text().strip()
        name = self.department_name_input.text().strip()
        faculty = self.faculty_input.text().strip()
        if not code or not name or not faculty:
            QMessageBox.warning(
                self, "Missing Information",
                "Please complete all department fields."
            )
            return
        try:
            department = Department(
                department_code=code, department_name=name, faculty=faculty
            )
            if add_department(department):
                QMessageBox.information(
                    self, "Success", "Department added successfully."
                )
                self.clear_department_form()
                self.load_departments()
            else:
                QMessageBox.warning(
                    self, "Add Failed", "The department could not be added."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not add department.\n\n{error}"
            )

    def search_department_records(self):
        value = self.department_search_input.text().strip()
        self.fill_table(
            self.department_table,
            search_department(value) if value else get_all_departments()
        )

    def select_department_row(self):
        row = self.department_table.currentRow()
        if row < 0:
            return
        self.department_code_input.setText(
            self.cell_text(self.department_table, row, 1)
        )
        self.department_name_input.setText(
            self.cell_text(self.department_table, row, 2)
        )
        self.faculty_input.setText(
            self.cell_text(self.department_table, row, 3)
        )

    def update_department_record(self):
        record_id = self.selected_id(self.department_table, "department")
        if record_id is None:
            return
        code = self.department_code_input.text().strip()
        name = self.department_name_input.text().strip()
        faculty = self.faculty_input.text().strip()
        if not code or not name or not faculty:
            QMessageBox.warning(
                self, "Missing Information",
                "Please complete all department fields."
            )
            return
        try:
            if update_department(record_id, code, name, faculty):
                QMessageBox.information(
                    self, "Success", "Department updated successfully."
                )
                self.clear_department_form()
                self.load_departments()
            else:
                QMessageBox.warning(
                    self, "Update Failed",
                    "The department could not be updated."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not update department.\n\n{error}"
            )

    def delete_department_record(self):
        record_id = self.selected_id(self.department_table, "department")
        if record_id is None:
            return
        answer = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete this department?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if answer == QMessageBox.StandardButton.Yes:
            try:
                if delete_department(record_id):
                    QMessageBox.information(
                        self, "Success", "Department deleted successfully."
                    )
                    self.clear_department_form()
                    self.load_departments()
                else:
                    QMessageBox.warning(
                        self, "Deletion Failed",
                        "The department could not be deleted."
                    )
            except Exception as error:
                QMessageBox.critical(
                    self, "Database Error",
                    f"Could not delete department.\n\n{error}"
                )

    def clear_department_form(self):
        self.department_code_input.clear()
        self.department_name_input.clear()
        self.faculty_input.clear()
        self.department_search_input.clear()
        self.department_table.clearSelection()

    # -------------------- RESULTS --------------------
    def create_results_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(12)

        heading = QLabel("Results Management")
        heading.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        description = QLabel(
            "Record and manage student assessment and examination results."
        )
        description.setStyleSheet("color: #64748B;")
        layout.addWidget(heading)
        layout.addWidget(description)

        form_frame = self.create_form_frame()
        form_layout = QFormLayout(form_frame)

        self.result_student_combo = QComboBox()
        self.result_course_combo = QComboBox()
        self.result_year_input = QLineEdit()
        self.result_year_input.setPlaceholderText("Example: 2026/2027")
        self.result_semester_combo = QComboBox()
        self.result_semester_combo.addItems(
            ["Semester 1", "Semester 2", "Semester 3"]
        )
        self.result_ca_input = QLineEdit("0")
        self.result_ca_input.setPlaceholderText("0 to 40")
        self.result_exam_input = QLineEdit("0")
        self.result_exam_input.setPlaceholderText("0 to 60")

        form_layout.addRow("Student:", self.result_student_combo)
        form_layout.addRow("Course:", self.result_course_combo)
        form_layout.addRow("Academic Year:", self.result_year_input)
        form_layout.addRow("Semester:", self.result_semester_combo)
        form_layout.addRow("CA Score (out of 40):", self.result_ca_input)
        form_layout.addRow("Exam Score (out of 60):", self.result_exam_input)
        layout.addWidget(form_frame)

        self.result_preview_label = QLabel(
            "Total: 0 / 100     Grade: F     Remark: Fail"
        )
        self.result_preview_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.result_preview_label.setStyleSheet(
            "background-color: white; padding: 10px; "
            "border: 1px solid #E2E8F0; border-radius: 6px;"
        )
        layout.addWidget(self.result_preview_label)

        self.result_ca_input.textChanged.connect(self.preview_result)
        self.result_exam_input.textChanged.connect(self.preview_result)

        buttons = QHBoxLayout()
        for text, handler in [
            ("Save Result", self.add_result_record),
            ("Update Selected", self.update_result_record),
            ("Delete Selected", self.delete_result_record),
            ("Clear Form", self.clear_result_form),
        ]:
            button = QPushButton(text)
            button.clicked.connect(handler)
            buttons.addWidget(button)
        layout.addLayout(buttons)

        search_layout = QHBoxLayout()
        self.result_search_input = QLineEdit()
        self.result_search_input.setPlaceholderText(
            "Search by student number, student name or course"
        )
        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_result_records)
        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.load_results)
        search_layout.addWidget(self.result_search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        layout.addLayout(search_layout)

        self.result_table = QTableWidget()
        self.configure_table(
            self.result_table,
            [
                "ID", "Student Number", "Student Name", "Course Code",
                "Course Name", "Academic Year", "Semester", "CA",
                "Exam", "Total", "Grade", "Remark"
            ]
        )
        self.result_table.itemSelectionChanged.connect(self.select_result_row)
        layout.addWidget(self.result_table)

        self.load_result_choices()
        self.load_results()
        return page

    def load_result_choices(self):
        self.result_student_combo.clear()
        self.result_course_combo.clear()

        students = get_all_students()
        courses = get_all_courses()

        for student in students:
            student_id, student_number, full_name = student[0], student[1], student[2]
            self.result_student_combo.addItem(
                f"{student_number} - {full_name}", student_id
            )

        for course in courses:
            course_id, course_code, course_name = course[0], course[1], course[2]
            self.result_course_combo.addItem(
                f"{course_code} - {course_name}", course_id
            )

    def preview_result(self):
        try:
            ca_score = float(self.result_ca_input.text() or 0)
            exam_score = float(self.result_exam_input.text() or 0)
            if not (0 <= ca_score <= 40 and 0 <= exam_score <= 60):
                raise ValueError
            result = Result(
                ca_score=ca_score,
                exam_score=exam_score
            )
            self.result_preview_label.setText(
                f"Total: {result.total_score:g} / 100     "
                f"Grade: {result.grade}     Remark: {result.remark}"
            )
        except ValueError:
            self.result_preview_label.setText(
                "Enter a valid CA score (0–40) and Exam score (0–60)."
            )

    def get_result_form_values(self):
        student_id = self.result_student_combo.currentData()
        course_id = self.result_course_combo.currentData()
        academic_year = self.result_year_input.text().strip()
        semester = self.result_semester_combo.currentText()

        if student_id is None or course_id is None:
            QMessageBox.warning(
                self, "Missing Records",
                "Please register at least one student and one course first."
            )
            return None

        if not academic_year:
            QMessageBox.warning(
                self, "Missing Information", "Please enter the academic year."
            )
            return None

        try:
            ca_score = float(self.result_ca_input.text())
            exam_score = float(self.result_exam_input.text())
            if not (0 <= ca_score <= 40 and 0 <= exam_score <= 60):
                raise ValueError
        except ValueError:
            QMessageBox.warning(
                self, "Invalid Scores",
                "CA must be between 0 and 40, and Exam must be between 0 and 60."
            )
            return None

        result = Result(
            student_id=student_id,
            course_id=course_id,
            academic_year=academic_year,
            semester=semester,
            ca_score=ca_score,
            exam_score=exam_score
        )
        return result

    def add_result_record(self):
        result = self.get_result_form_values()
        if result is None:
            return
        try:
            result_id = add_result(result)
            if result_id:
                QMessageBox.information(
                    self, "Success", "Student result saved successfully."
                )
                self.clear_result_form()
                self.load_results()
            else:
                QMessageBox.warning(
                    self, "Save Failed", "The result could not be saved."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not save result.\n\n{error}"
            )

    def load_results(self):
        self.fill_table(self.result_table, get_all_results())
        self.update_dashboard_counts()

    def search_result_records(self):
        value = self.result_search_input.text().strip()
        records = search_result(value) if value else get_all_results()
        self.fill_table(self.result_table, records)

    def select_result_row(self):
        row = self.result_table.currentRow()
        if row < 0:
            return

        student_number = self.cell_text(self.result_table, row, 1)
        course_code = self.cell_text(self.result_table, row, 3)

        for index in range(self.result_student_combo.count()):
            if self.result_student_combo.itemText(index).startswith(student_number + " -"):
                self.result_student_combo.setCurrentIndex(index)
                break

        for index in range(self.result_course_combo.count()):
            if self.result_course_combo.itemText(index).startswith(course_code + " -"):
                self.result_course_combo.setCurrentIndex(index)
                break

        self.result_year_input.setText(self.cell_text(self.result_table, row, 5))
        semester = self.cell_text(self.result_table, row, 6)
        semester_index = self.result_semester_combo.findText(semester)
        if semester_index >= 0:
            self.result_semester_combo.setCurrentIndex(semester_index)

        self.result_ca_input.setText(self.cell_text(self.result_table, row, 7))
        self.result_exam_input.setText(self.cell_text(self.result_table, row, 8))
        self.preview_result()

    def update_result_record(self):
        result_id = self.selected_id(self.result_table, "result")
        if result_id is None:
            return
        result = self.get_result_form_values()
        if result is None:
            return
        try:
            updated = update_result(
                result_id,
                result.student_id,
                result.course_id,
                result.academic_year,
                result.semester,
                result.ca_score,
                result.exam_score,
                result.total_score,
                result.grade,
                result.remark
            )
            if updated:
                QMessageBox.information(
                    self, "Success", "Student result updated successfully."
                )
                self.clear_result_form()
                self.load_results()
            else:
                QMessageBox.warning(
                    self, "Update Failed", "The result could not be updated."
                )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not update result.\n\n{error}"
            )

    def delete_result_record(self):
        result_id = self.selected_id(self.result_table, "result")
        if result_id is None:
            return
        answer = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete this result?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if answer == QMessageBox.StandardButton.Yes:
            try:
                if delete_result(result_id):
                    QMessageBox.information(
                        self, "Success", "Student result deleted successfully."
                    )
                    self.clear_result_form()
                    self.load_results()
                else:
                    QMessageBox.warning(
                        self, "Deletion Failed",
                        "The result could not be deleted."
                    )
            except Exception as error:
                QMessageBox.critical(
                    self, "Database Error",
                    f"Could not delete result.\n\n{error}"
                )

    def clear_result_form(self):
        if self.result_student_combo.count():
            self.result_student_combo.setCurrentIndex(0)
        if self.result_course_combo.count():
            self.result_course_combo.setCurrentIndex(0)
        self.result_year_input.clear()
        self.result_semester_combo.setCurrentIndex(0)
        self.result_ca_input.setText("0")
        self.result_exam_input.setText("0")
        self.result_search_input.clear()
        self.result_table.clearSelection()
        self.preview_result()

    # -------------------- COMMON UTILITIES --------------------
    def create_form_frame(self):
        frame = QFrame()
        frame.setStyleSheet(
            "QFrame { background-color: white; border: 1px solid #E2E8F0; "
            "border-radius: 10px; }"
        )
        return frame

    @staticmethod
    def cell_text(table, row, column):
        item = table.item(row, column)
        return item.text() if item is not None else ""

    def update_dashboard_counts(self):
        try:
            self.student_count_label.setText(str(len(get_all_students())))
            self.course_count_label.setText(str(len(get_all_courses())))
            self.department_count_label.setText(str(len(get_all_departments())))
            self.result_count_label.setText(str(len(get_all_results())))
        except Exception:
            pass

    # -------------------- PAGE NAVIGATION --------------------
    def show_dashboard(self):
        self.pages.setCurrentWidget(self.dashboard_page)
        self.update_dashboard_counts()

    def show_students(self):
        self.pages.setCurrentWidget(self.students_page)
        self.load_students()

    def show_courses(self):
        self.pages.setCurrentWidget(self.courses_page)
        self.load_courses()

    def show_departments(self):
        self.pages.setCurrentWidget(self.departments_page)
        self.load_departments()

    def show_results(self):
        self.pages.setCurrentWidget(self.results_page)
        self.load_result_choices()
        self.load_results()


if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    window = CampusTrackDashboard()
    window.show()
    sys.exit(app.exec())
