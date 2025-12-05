from abc import ABC, abstractmethod
from datetime import date

class BaseEmployee(ABC):
    def __init__(self, name, age, salary, start_year):
        self.name = name
        self.age = age
        self._salary = salary
        self.start_year = start_year

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value <= 0:
            raise ValueError("Salary must be positive")
        self._salary = value

    @property
    def experience(self):
        return date.today().year - self.start_year

    @abstractmethod
    def introduce(self):
        """Every employee must introduce themselves."""
        pass

    @abstractmethod
    def calculate_bonus(self):
        """Every employee must define how their bonus is calculated."""
        pass
