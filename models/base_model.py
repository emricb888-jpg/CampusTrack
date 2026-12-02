
from abc import ABC, abstractmethod


class BaseModel(ABC):
    """
    Parent class for CampusTrack model classes.
    It provides a common structure for other models.
    """

    def __init__(self, record_id=None):
        self.__record_id = record_id

    # Encapsulation: controlled access to the record ID
    @property
    def record_id(self):
        return self.__record_id

    @record_id.setter
    def record_id(self, value):
        if value is not None and value <= 0:
            raise ValueError("Record ID must be a positive number.")
        self.__record_id = value

    # Abstraction: child classes must provide their own description
    @abstractmethod
    def get_details(self):
        pass

    def __str__(self):
        return self.get_details()
