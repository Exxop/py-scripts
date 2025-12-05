"""
Lecturers can teach multiple subjects and 
notify students of updates.

"""
from .base import Employee

class Lecturer(Employee):
    def __init__(self, name, age, salary, start_year, department, contract_duration):
        super().__init__(name, age, salary, start_year)
        self.department = department
        self.__contract_duration = contract_duration
        self.subjects = []
        self._subscribers = [] # student (Obersevr pattern)

    @property
    def contract_duration(self):
        return self.__contract_duration

    @contract_duration.setter
    def contract_duration(self, years):
        if years <= 0:
            raise ValueError("Contract duration must be positive")
        self.__contract_duration = years
    
    
    def add_subjects(self, subject):
        self.subjects.append(subject)

        
    def attach(self, student):
        self._subscribers.append(student)

        
    def notify(self, message):
        for student in self._subscribers:
            student.update(message)

        
    def announce(self, message):
        print(f"📢 Lecturer {self.name}: {message}")
        self.notify(f"Announcement from {self.name}: {message}")

        
    def introduce(self):
        base = super().introduce()
        return f"{base} I’m a lecturer in {self.department} handling {len(self.subjects)} subjects."
