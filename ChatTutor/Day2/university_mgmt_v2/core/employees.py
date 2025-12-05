from datetime import date
from .base_employee import BaseEmployee

class Employee(BaseEmployee):
    def __init__(self, name, age, salary, start_year):
        self.name = name
        self.age = age
        self.__salary = salary
        self.start_year = start_year

    # Readable, validated salary
    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Salary must be a number")
        if value <= 0:
            raise ValueError("Salary must be positive")
        self.__salary = value

    # Derived property: read-only
    @property
    def experience(self):
        return date.today().year - self.start_year

    def introduce(self):
        return (
            f"I’m {self.name}, {self.age} years old, "
            f"earning ${self.salary:,} per year with {self.experience} years of experience."
        )

    def calculate_bonus(self):
        # Default 5% of salary
        return self.salary * 0.05


class Lecturer(Employee):
    def __init__(self, name, age, salary, start_year, department, contract_duration):
        super().__init__(name, age, salary, start_year)
        self.department = department
        self.__contract_duration = contract_duration
        self.__subjects = []  # private list of subjects
        self._subscribers = []  # for observer pattern


    # Property for contract duration (wid validation)
    @property
    def contract_duration(self):
        return self.__contract_duration

    @contract_duration.setter
    def contract_duration(self, years):
        if years <= 0:
            raise ValueError("Contract duration must be a positive number")
        self.__contract_duration = years


    # read-only computed property
    @property
    def experience(self):
        return date.today().year - self.start_year


    # Read-only property for subjects
    @property
    def subjects(self):
        return tuple(self.__subjects)  # immutable view

    def add_subject(self, subject: str):
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Subject name must be valid string")
        self.__subjects.append(subject.strip())


    # def add_subject(self, subject):
    #     self.subjects.append(subject)

    def attach(self, student):
        self._subscribers.append(student)

    def notify(self, message):
        for s in self._subscribers:
            s.update(message)

    def announce(self, message):
        print(f"📢 Lecturer {self.name} announces: {message}")
        self.notify(message)
    
    def calculate_bonus(self):
        # Lecturers get 10% + 2% per year of experience
        return self.salary * (0.10 + 0.02 * min(self.experience, 5))


    def introduce(self):
        return f"I’m Dr. {self.name}, lecturer in {self.department}, with {self.experience} years of experience."

class TeachingAssistant(Employee):
    def __init__(self, name, age, salary, start_year, department, supervisor=None):
        super().__init__(name, age, salary, start_year)
        self.department = department
        self._supervisor = supervisor # protected (can be updated later)

    @property
    def supervisor(self):
        return self._supervisor

    @supervisor.setter
    def supervisor(self, name):
        if name and not isinstance(name, str):
            raise TypeError("Supervisor name must be a string")
        self._supervisor = name

    def calculate_bonus(self):
        # TAs get 4% + 1% per year of experience (capped at 3 years)
        return self.salary * (0.04 + 0.01 * min(self.experience, 3))

    def introduce(self):
        base = super().introduce()
        supervisor_info = f", supervised by {self.supervisor}" if self.supervisor else ""
        return f"{base} I’m a teaching assistant in the {self.department} department{supervisor_info}."


class Administrator(Employee):
    def __init__(self, name, age, salary, start_year, department):
        super().__init__(name, age, salary, start_year)
        self.department = department

    
    def calculate_bonus(self):
        # Admins get a flat 8% bonus
        return self.salary * 0.08

    def introduce(self):
        base = super().introduce()
        return f"{base} I work in the {self.department} department."






# class Employee:
#     def __init__(self, name, age, salary, start_year):
#         self.name = name
#         self.age = age
#         self.__salary = salary
#         self.start_year = start_year

#     # Readable, validated salary
#     @property
#     def salary(self):
#         return self.__salary

#     @salary.setter
#     def salary(self, value):
#         if not isinstance(value, (int, float)):
#             raise TypeError("Salary must be a number")
#         if value <= 0:
#             raise ValueError("Salary must be positive")
#         self.__salary = value

#     # Derived property: read-only
#     @property
#     def experience(self):
#         return date.today().year - self.start_year

#     def introduce(self):
#         return (
#             f"I’m {self.name}, {self.age} years old, "
#             f"earning ${self.salary:,} per year with {self.experience} years of experience."
#         )
