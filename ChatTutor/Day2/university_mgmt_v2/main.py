# Central test script tying it all together.
from datetime import date
from core.employee_factory import EmploymentFactory
from core.hr_database import HRDatabase
from core.notifcations import Student
from core.payroll import PayrollSystem

from core.university import University
from core.department import Department



# Create university
uni = University("TechVille University")

# Create departments
ai_dept = Department("Artificial Intelligence", "AI003")
cs_dept = Department("Computer Science", "CS201")

# Register departments
uni.add_department(ai_dept)
uni.add_department(cs_dept)


# Create employees using factory
lecturer = EmploymentFactory.create("lecturer", "Dr, Addo", 34, 98000, 2014, "A1", 5 )
assistant = EmploymentFactory.create("assistant", "Elina", 21, 34000, 2016, "AI")
admin = EmploymentFactory.create("administrator", "Thomas", 50, 59000, 2010, "Records")


# Assign to departments (Composition)
ai_dept.add_employee(lecturer)
ai_dept.add_employee(assistant)
cs_dept.add_employee(admin)


# Start a project (Aggregation)
project = uni.start_project("Deep Learning Research", date(2026, 6, 1), 120000)
project.assign_employee(lecturer)
project.assign_employee(assistant)

## Display summaries
uni.show_summary()
ai_dept.list_employees()
project.show_team()


### Singleton HR database
# hr = HRDatabase()
# hr.list_employees()

### Run payroll
# payroll = PayrollSystem([lecturer, assistant, admin])
# payroll.process_payroll()

### Oberserver pattern demo
# alice = Student("Alice")
# bob = Student("Bob")

# lecturer.attach(alice)
# lecturer.attach(bob)/


# lecturer.announce("New Deep Learning assignment uploaded!")

