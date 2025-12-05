from datetime import date

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old"


class Employee(Person):
    def __init__(self, name, age, salary, start_year):
        super().__init__(name, age)
        self.salary = salary
        self.start_year = start_year

    
    @property
    def years_of_service(self):
        return date.today().year - self.start_year

    
    def introduce(self):
        base = super().introduce()
        return f"{base} I've been working for {self.years_of_service} years"


class Manager(Employee):
    def __init__(self, name, age, salary, start_year, department):
        super().__init__(name, age, salary, start_year)
        self.department = department
        self.team = []


    def add_employee(self, employee):
        self.team.append(employee)

    
    def introduce(self):
        base = super().introduce()
        return f"{base} I manage the {self.department} department with {len(self.team)} members."



class Intern(Employee):
    def __init__(self, name, age, salary, start_year, duration_months):
        super().__init__(name, age, salary, start_year)
        self.duration_months = duration_months


    def introduce(self):
        base = super().introduce()
        return f"{base} I’m an intern for {self.duration_months} months."



class Lecturer(Employee):
    def __init__(self, name, age, salary, start_year, department, contract_duration):
        super().__init__(name, age, salary, start_year)
        self.department = department
        self.contract_duration = contract_duration
        self.subjects = []

    @property
    def experience(self):
        return date.today().year - self.start_year


    def add_subject(self, subject: str):
        self.subjects.append(subject)


    def introduce(self):
        base = super().introduce()
        return (
            f"{base} I lecture in the {self.department} department, "
            f"teach {len(self.subjects)} subject(s), "
            f"and have {self.experience} years of teaching experience."
        )

class TeachingAssistant(Employee):
    def __init__(self, name, age, salary, start_year, department):
        super().__init__(name, age, salary, start_year)
        self.department = department

    
    def introduce(self):
        base = super().introduce()
        return f"{base} I’m a teaching assistant in the {self.department} department."



class Administrator(Employee):
    def __init__(self, name, age, salary, start_year, department):
        super().__init__(name, age,salary, start_year)
        self.start_year = start_year
        self.department = department

    def introduce(self):
        base = super().introduce()
        return f"{base} I work in the {self.department} department."



# lec = Lecturer("Max", 50, 30000, 2001, "Electronical", 9)
# lec.add_subjects("Physics")
# lec.add_subjects("Maths")
# lecIntro = lec.introduce()

# manager = Manager("Alice", 35, 23000, 2019, "Engineering")
# emp1 = Employee("Jane", 24, 12000, 2020)
# intern = Intern("Bobo", 20, 9000, 2021, 6)

# manager.add_employee(emp1)
# manager.add_employee(intern)


# for person in [manager, emp1, intern]:
#     print(person.introduce())


lecturer = Lecturer("Dr. Smith", 45, 85000, 2010, "Computer Science", contract_duration=3)
lecturer.add_subject("Artificial Intelligence")
lecturer.add_subject("Data Structures")

ta = TeachingAssistant("Alice", 26, 30000, 2022, "Computer Science")
admin = Administrator("John", 40, 50000, 2018, "Admissions")

for person in [lecturer, ta, admin]:
    print(person.introduce())
