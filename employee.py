class Employee:
    def __init__(self, emp_id, name, department, basic_salary, allowance, deductions):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deductions = deductions

    def calculate_net_salary(self):
        return self.basic_salary + self.allowance - self.deductions

    def get_employee_type(self):
        return "General"

    def display_details(self):
        print("\nEmployee id:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Basic Salary:", self.basic_salary)
        print("Allowance:", self.allowance)
        print("Deduction:", self.deductions)

    def to_record(self):
        return "|".join([
            self.get_employee_type(),
            self.emp_id,
            self.name,
            self.department,
            str(self.basic_salary),
            str(self.allowance),
            str(self.deductions),
        ])


class PermanentEmployee(Employee):
    def get_employee_type(self):
        return "Permanent"


class ContractEmployee(Employee):
    def get_employee_type(self):
        return "Contract"
