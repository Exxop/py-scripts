from .mixins import LoggableMixin, ExportableMixin
from datetime import date

class Project(LoggableMixin, ExportableMixin):
    def __init__(self, title, deadline, budget):
        self.title = title
        self.deadline = deadline
        self.budget = budget 
        self.assigned_team = []  # Aggregation: team can exist outside project


    def assign_employee(self, employee):
        self.assigned_team.append(employee)
        self.log(f"Assigned {employee.name} to project '{self.title}'")



    def show_team(self):
        print(f"\n📁 Project: {self.title}")
        for emp in self.assigned_team:
            print(f" - {emp.name}, {emp.__class__.__name__}")