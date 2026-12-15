from employee import Employee, PermanentEmployee, ContractEmployee
from storage import load_employees, append_employee, save_employees


class EmployeeNotFoundError(Exception):
    pass


class InvalidEmployeeDataError(Exception):
    pass


def get_amount(message):
    try:
        amount = float(input(message))

        if amount < 0:
            raise InvalidEmployeeDataError(
                "Amount cannot be negative."
            )

        return amount

    except ValueError:
        raise InvalidEmployeeDataError(
            "Please enter a valid number."
        )


def find_employee(emp_id, employees):
    for employee in employees:
        if employee.emp_id == emp_id:
            return employee

    raise EmployeeNotFoundError("Employee not found!")


# 1. Add Employee
def add_employee():
    employees = load_employees()

    emp_id = input("Enter Employee ID: ").strip()

    assert emp_id != "", "Employee ID cannot be empty."

    if any(emp.emp_id == emp_id for emp in employees):
        raise InvalidEmployeeDataError("Employee ID already exists.")

    name = input("Enter Employee Name: ").strip()
    department = input("Enter Department: ").strip()

    if not name or not department:
        raise InvalidEmployeeDataError(
            "Name and department cannot be empty."
        )

    print("1. Permanent Employee")
    print("2. Contract Employee")

    emp_type = input("Select Employee Type: ")

    if emp_type == "1":
        employee_class = PermanentEmployee
    elif emp_type == "2":
        employee_class = ContractEmployee
    else:
        raise InvalidEmployeeDataError("Invalid employee type.")

    basic = get_amount("Enter Basic Salary: ")
    allowance = get_amount("Enter Allowance: ")
    deductions = get_amount("Enter Deductions: ")

    employee = employee_class(
        emp_id, name, department, basic, allowance, deductions
    )

    append_employee(employee)

    print("\nEmployee added successfully!")


# 2. View Employees
def view_employees():
    employees = load_employees()

    if not employees:
        print("No employee records found.")
        return

    for employee in employees:
        employee.display_details()
        print("-" * 35)


# 3. Search Employee
def search_employee():
    employees = load_employees()

    emp_id = input("Enter Employee ID to search: ").strip()

    employee = find_employee(emp_id, employees)
    employee.display_details()


# 4. Update Employee
def update_employee():
    employees = load_employees()

    emp_id = input("Enter Employee ID to update: ").strip()

    employee = find_employee(emp_id, employees)

    print("Enter new employee details:")

    name = input("Enter Name: ").strip()
    department = input("Enter Department: ").strip()

    if not name or not department:
        raise InvalidEmployeeDataError(
            "Name and department cannot be empty."
        )

    employee.name = name
    employee.department = department
    employee.basic_salary = get_amount("Enter Basic Salary: ")
    employee.allowance = get_amount("Enter Allowance: ")
    employee.deductions = get_amount("Enter Deductions: ")

    save_employees(employees)

    print("\nEmployee updated successfully!")


# 5. Delete Employee
def delete_employee():
    employees = load_employees()

    emp_id = input("Enter Employee ID to delete: ").strip()

    employee = find_employee(emp_id, employees)

    employees.remove(employee)

    save_employees(employees)

    print("\nEmployee deleted successfully!")


# 6. Calculate Salary
def calculate_salary():
    employees = load_employees()

    if not employees:
        print("No employee records found.")
        return

    # map and lambda functions
    salaries = list(
        map(lambda emp: emp.calculate_net_salary(), employees)
    )

    print("\nEmployee Salary Report")

    for employee, salary in zip(employees, salaries):
        print(
            employee.emp_id,
            employee.name,
            "Net Salary:", salary
        )