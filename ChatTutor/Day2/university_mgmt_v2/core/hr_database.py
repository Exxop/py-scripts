# Implements Singleton Pattern (only one HR registry across the system)


class HRDatabase:
    _instance = None

    # control the creating of new objects
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls) # creates object instance if no instnace is already created
            cls._instance._employees = []  # Initializes data store
        return cls._instance # Returns the same instance always 


    def register_employee(self, employee):
        self._employees.append(employee)
        print(f"✅ Registered {employee.name} in HR database.")
    
    def list_employees(self):
        print("\n=== 👩‍💼 All Registered Employees ===")
        for e in self._employees:
            print(f"- {e.name} ({e.__class__.__name__})")