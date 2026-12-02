
from models.base_model import BaseModel


class Student(BaseModel):

    def __init__(self, student_id=None, full_name=None, email=None,
                 department=None, level=None):

        super().__init__(student_id)

        self.__full_name = full_name
        self.__email = email
        self.__department = department
        self.__level = level

    @property
    def student_id(self):
        return self.record_id

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        self.__full_name = value

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        self.__email = value

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, value):
        self.__department = value

    @property
    def level(self):
        return self.__level

    @level.setter
    def level(self, value):
        self.__level = value

    def get_details(self):
        return (
            f"Student: {self.full_name}, "
            f"Email: {self.email}, "
            f"Department: {self.department}, "
            f"Level: {self.level}"
        )

    def save(self):
        from services.student_service import add_student
        return add_student(self)

    def __str__(self):
        return self.get_details()
