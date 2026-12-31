import unittest
from contacts_manager import validate_phone, validate_email


class TestContactManager(unittest.TestCase):

    def test_valid_phone(self):
        valid, phone = validate_phone("9876543210")
        self.assertTrue(valid)
        self.assertEqual(phone, "9876543210")

    def test_invalid_phone(self):
        valid, phone = validate_phone("12345")
        self.assertFalse(valid)

    def test_valid_email(self):
        self.assertTrue(validate_email("test@gmail.com"))

    def test_invalid_email(self):
        self.assertFalse(validate_email("testgmail.com"))


if __name__ == "__main__":
    unittest.main()