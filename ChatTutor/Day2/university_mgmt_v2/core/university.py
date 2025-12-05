from .department import Department
from .project import Project
from datetime import date

class University:
    def __init__(self, name):
        self.name = name
        self.departments = []
        self.projects = []

    def add_department(self, department):
        self.departments.append(department)

    def start_project(self, title, deadline, budget):
        project = Project(title, deadline, budget)
        self.projects.append(project)
        return project

    def show_summary(self):
        print(f"\n🎓 University: {self.name}")
        print(f"Departments: {len(self.departments)}, Projects: {len(self.projects)}")
        for d in self.departments:
            print(f" - {d.name} ({len(d.employees)} staff)")
