from employee import Employee, PermanentEmployee, ContractEmployee

FILE_NAME = "employees.txt"


def load_employees():
    employees = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    data = line.strip().split("|")

                    if len(data) != 7:
                        continue

                    emp_type, emp_id, name, department = data[:4]
                    basic, allowance, deductions = map(float, data[4:])

                    if emp_type == "Permanent":
                        emp = PermanentEmployee(
                            emp_id, name, department,
                            basic, allowance, deductions
                        )
                    elif emp_type == "Contract":
                        emp = ContractEmployee(
                            emp_id, name, department,
                            basic, allowance, deductions
                        )
                    else:
                        emp = Employee(
                            emp_id, name, department,
                            basic, allowance, deductions
                        )

                    employees.append(emp)

                except (ValueError, IndexError):
                    continue

    except FileNotFoundError:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            pass

    return employees


# Append mode
def append_employee(employee):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(employee.to_record() + "\n")


# Write mode
def save_employees(employees):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for employee in employees:
            file.write(employee.to_record() + "\n")