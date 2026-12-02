
from models.base_model import BaseModel


class Department(BaseModel):

    def __init__(self, department_id=None, department_code=None,
                 department_name=None, faculty=None):

        super().__init__(department_id)

        self.__department_code = department_code
        self.__department_name = department_name
        self.__faculty = faculty

    @property
    def department_id(self):
        return self.record_id

    @property
    def department_code(self):
        return self.__department_code

    @department_code.setter
    def department_code(self, value):
        self.__department_code = value

    @property
    def department_name(self):
        return self.__department_name

    @department_name.setter
    def department_name(self, value):
        self.__department_name = value

    @property
    def faculty(self):
        return self.__faculty

    @faculty.setter
    def faculty(self, value):
        self.__faculty = value

    def get_details(self):
        return (
            f"Department: {self.department_code} - "
            f"{self.department_name}, Faculty: {self.faculty}"
        )

    def __str__(self):
        return self.get_details()
