
from models.base_model import BaseModel


class Result(BaseModel):

    def __init__(
        self,
        result_id=None,
        student_id=None,
        course_id=None,
        academic_year=None,
        semester=None,
        ca_score=0,
        exam_score=0
    ):

        super().__init__(result_id)

        self.__student_id = student_id
        self.__course_id = course_id
        self.__academic_year = academic_year
        self.__semester = semester
        self.__ca_score = ca_score
        self.__exam_score = exam_score

    @property
    def result_id(self):
        return self.record_id

    @property
    def student_id(self):
        return self.__student_id

    @student_id.setter
    def student_id(self, value):
        self.__student_id = value

    @property
    def course_id(self):
        return self.__course_id

    @course_id.setter
    def course_id(self, value):
        self.__course_id = value

    @property
    def academic_year(self):
        return self.__academic_year

    @academic_year.setter
    def academic_year(self, value):
        self.__academic_year = value

    @property
    def semester(self):
        return self.__semester

    @semester.setter
    def semester(self, value):
        self.__semester = value

    @property
    def ca_score(self):
        return self.__ca_score

    @ca_score.setter
    def ca_score(self, value):
        if not 0 <= value <= 40:
            raise ValueError("CA score must be between 0 and 40.")
        self.__ca_score = value

    @property
    def exam_score(self):
        return self.__exam_score

    @exam_score.setter
    def exam_score(self, value):
        if not 0 <= value <= 60:
            raise ValueError("Exam score must be between 0 and 60.")
        self.__exam_score = value

    @property
    def total_score(self):
        return self.calculate_total()

    @property
    def grade(self):
        return self.calculate_grade()

    @property
    def remark(self):
        return self.calculate_remark()

    def calculate_total(self):
        return self.ca_score + self.exam_score

    def calculate_grade(self):

        if self.total_score >= 80:
            return "A"
        elif self.total_score >= 70:
            return "B"
        elif self.total_score >= 60:
            return "C"
        elif self.total_score >= 50:
            return "D"
        else:
            return "F"

    def calculate_remark(self):

        if self.grade == "A":
            return "Excellent"
        elif self.grade == "B":
            return "Very Good"
        elif self.grade == "C":
            return "Good"
        elif self.grade == "D":
            return "Pass"
        else:
            return "Fail"

    def get_details(self):
        return (
            f"Result: Student {self.student_id}, "
            f"Course {self.course_id}, "
            f"Total {self.total_score}, "
            f"Grade {self.grade}, "
            f"Remark {self.remark}"
        )

    def __str__(self):
        return self.get_details()
