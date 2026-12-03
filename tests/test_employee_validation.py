
import unittest

from fundamentals.employee_validation import (
    is_valid_employee_name,
    is_valid_employee_age,
    create_employee
)


class TestEmployeeValidation(unittest.TestCase):

    def test_valid_employee_name(self):
        result = is_valid_employee_name("Abdulqudus")
        self.assertTrue(result)

    def test_empty_employee_name(self):
        result = is_valid_employee_name("")
        self.assertFalse(result)

    def test_name_with_only_spaces(self):
        result = is_valid_employee_name("   ")
        self.assertFalse(result)

    def test_valid_employee_age(self):
        result = is_valid_employee_age(23)
        self.assertTrue(result)

    def test_negative_employee_age(self):
        result = is_valid_employee_age(-5)
        self.assertFalse(result)

    def test_invalid_employee_age_type(self):
        result = is_valid_employee_age("twenty")
        self.assertFalse(result)

    def test_boolean_is_not_valid_age(self):
        result = is_valid_employee_age(True)
        self.assertFalse(result)

    def test_create_valid_employee(self):
        employee = create_employee(
            employee_name="Abdulqudus",
            employee_age=23,
            department="Software Development"
        )

        self.assertIsNotNone(employee)
        self.assertEqual(employee["name"], "Abdulqudus")
        self.assertEqual(employee["age"], 23)

    def test_create_employee_with_invalid_age(self):
        employee = create_employee(
            employee_name="Abdulqudus",
            employee_age=-5,
            department="Software Development"
        )

        self.assertIsNone(employee)


if __name__ == "__main__":
    unittest.main()
