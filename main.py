from Operation import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee,
    calculate_salary,
    EmployeeNotFoundError,
    InvalidEmployeeDataError
)


def main():

    while True:

        print("\n================================")
        print("   EMPLOYEE MANAGEMENT SYSTEM")
        print("================================")

        menu = [
            "Add New Employee",
            "View All Employees",
            "Search Employee",
            "Update Employee",
            "Delete Employee",
            "Calculate Net Salary",
            "Exit"
        ]

        for number in range(1, 8):
            print(f"{number}. {menu[number - 1]}")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice < 1 or choice > 7:
                print("Invalid choice. Try again.")
                continue

            if choice == 1:
                add_employee()

            elif choice == 2:
                view_employees()

            elif choice == 3:
                search_employee()

            elif choice == 4:
                update_employee()

            elif choice == 5:
                delete_employee()

            elif choice == 6:
                calculate_salary()

            elif choice == 7:
                print("Thank you for using the application!")
                break

        except ValueError:
            print("Please enter a valid menu number.")

        except AssertionError as error:
            print("Validation Error:", error)

        except EmployeeNotFoundError as error:
            print(error)

        except InvalidEmployeeDataError as error:
            print("Input Error:", error)

        except Exception as error:
            print("Unexpected Error:", error)


if __name__ == "__main__":
    main()