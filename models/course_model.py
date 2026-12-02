
from models.base_model import BaseModel


class Course(BaseModel):

    def __init__(self, course_id=None, course_code=None,
                 course_name=None, department=None, credit_hours=3):

        super().__init__(course_id)

        self.__course_code = course_code
        self.__course_name = course_name
        self.__department = department
        self.__credit_hours = credit_hours

    @property
    def course_id(self):
        return self.record_id

    @property
    def course_code(self):
        return self.__course_code

    @course_code.setter
    def course_code(self, value):
        self.__course_code = value

    @property
    def course_name(self):
        return self.__course_name

    @course_name.setter
    def course_name(self, value):
        self.__course_name = value

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, value):
        self.__department = value

    @property
    def credit_hours(self):
        return self.__credit_hours

    @credit_hours.setter
    def credit_hours(self, value):
        if value < 1:
            raise ValueError("Credit hours must be at least 1.")

        self.__credit_hours = value

    def get_details(self):
        return (
            f"Course: {self.course_code} - {self.course_name}, "
            f"Department: {self.department}, "
            f"Credit Hours: {self.credit_hours}"
        )

    def __str__(self):
        return self.get_details()
