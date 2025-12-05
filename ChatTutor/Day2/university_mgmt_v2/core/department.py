from .mixins import LoggableMixin

class Department(LoggableMixin):
    def __init__(self, name, code):
        self.name = name
        self.code = code
        self.employees = []


    def add_employee(self, employee):
        self.employees.append(employee)
        self.log(f"Added {employee.name} to {self.name} department")

    def list_employees(self):
        print(f"\n🏢 Department: {self.name} ({self.code})")
        for emp in self.employees:
            print(f"- {emp.name}, ${emp.salary:,.2f}")