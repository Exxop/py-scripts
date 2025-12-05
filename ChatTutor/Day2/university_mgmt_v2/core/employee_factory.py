# Implements the Factory Pattern
from .hr_database import HRDatabase
from .employees import Lecturer, TeachingAssistant, Administrator

class EmploymentFactory:
    @staticmethod
    def create(role, *args, **kwargs):
        """Creates an employee of the given role and registers them automatically."""
        role = role.lower()

        if role == "lecturer":
            employee = Lecturer(*args, **kwargs)
        elif role in ["assistant", "ta", "teachingassistant"]:
            employee = TeachingAssistant(*args, **kwargs)        
        elif role in ["admin", "administrator"]:
            employee = Administrator(*args, **kwargs)        
        else:
            raise ValueError(f"❌ Unknown role: {role}")


        # Automatically register with the Singleton HRDatabase
        hr = HRDatabase()
        hr.register_employee(employee)
        return employee