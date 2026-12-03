
def is_valid_employee_name(employee_name):
    """Check that the employee name is not empty."""

    if not isinstance(employee_name, str):
        return False

    return bool(employee_name.strip())


def is_valid_employee_age(employee_age):
    """Check that the employee age is a positive integer."""

    if isinstance(employee_age, bool):
        return False

    if not isinstance(employee_age, int):
        return False

    return employee_age > 0


def create_employee(employee_name, employee_age, department):
    """Validate employee details and create an employee record."""

    if not is_valid_employee_name(employee_name):
        return None

    if not is_valid_employee_age(employee_age):
        return None

    if not is_valid_employee_name(department):
        return None

    employee = {
        "name": employee_name.strip(),
        "age": employee_age,
        "department": department.strip()
    }

    return employee


def display_employee(employee):
    """Display employee information in a readable format."""

    if employee is None:
        print("Sorry, we could not create this employee record.")
        return

    print("\n===== EMPLOYEE INFORMATION =====")
    print(f"Employee Name: {employee['name']}")
    print(f"Employee Age: {employee['age']}")
    print(f"Department: {employee['department']}")


def main():
    # Test 1: Valid employee information
    employee = create_employee(
        employee_name="Abdulqudus",
        employee_age=23,
        department="Software Development"
    )
    display_employee(employee)

    # Test 2: Empty employee name
    employee = create_employee(
        employee_name="",
        employee_age=23,
        department="Software Development"
    )
    display_employee(employee)

    # Test 3: Invalid employee age
    employee = create_employee(
        employee_name="John",
        employee_age=-5,
        department="IT"
    )
    display_employee(employee)

if __name__ == "__main__":
    main()
