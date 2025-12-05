from .base import Employee

class TeachingAssistant(Employee):
    def __init__(self, name, age, salary, start_year, department):
        super().__init__(name, age, salary, start_year)
        self.department = department

    
    def introduce(self):
        base = super().introduce()
        return f"{base} I’m a teaching assistant in the {self.department} department."
 