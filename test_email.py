import unittest
from email_validator import validate_email

class TestEmail(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(validate_email("farah@example.com"))

    def test_valid_work_email(self):
        self.assertTrue(validate_email("nurse2026@mentcare.org"))

    def test_missing_at(self):
        self.assertFalse(validate_email("farah.example.com"))

    def test_double_at(self):
        self.assertFalse(validate_email("farah@@gmail.com"))

    def test_email_with_space(self):
        self.assertFalse(validate_email("farah ali@gmail.com"))

    def test_dot_at_end(self):
        self.assertFalse(validate_email("farah@gmail."))

    def test_dot_at_start(self):
        self.assertFalse(validate_email("farah@.com"))
