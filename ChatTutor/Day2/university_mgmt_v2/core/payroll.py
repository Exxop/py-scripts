class PayrollSystem:
    def __init__(self, employees):
        self.employees = employees

    
    def process_payroll(self):
        print("\n💰 Payroll Processing:")
        for emp in self.employees:
            bonus = emp.calculate_bonus()
            print(f"{emp.name:<15} | Base Salary: ${emp.salary:>8,.2f} | Bonus: ${bonus:>8,.2f}")

