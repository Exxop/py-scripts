"""Your base Employee class — every employee type inherits this."""

from datetime import date

class Employee:
    def __init__(self, name, age, salary, start_year):
        self.name = name
        self.age = age
        self.salary = salary
        self.start_year = start_year

    
    @property
    def experience(self):
        return date.today().year - self.start_year

    
    def introduce(self):
        base = super().introduce()
        return f"I’m {self.name}, {self.age} years old with {self.experience} years of experience."
