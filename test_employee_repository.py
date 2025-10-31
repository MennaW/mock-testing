import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):
    @patch('employee_repository.requests.get')
    def test_successful_retrieval(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository("http://fakeapi.com/employees")
        employees = repo.get_employees()

        self.assertEqual(len(employees), 3)
        self.assertEqual(employees[0]["name"], "Bob")
        self.assertEqual(employees[-1]["name"], "Alice")

    @patch('employee_repository.requests.get')
    def test_sorting_by_id(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice"},
            {"id": 1, "name": "Bob"},
            {"id": 2, "name": "Charlie"}
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository("http://fakeapi.com/employees")
        employees = repo.get_employees()
        self.assertEqual([e["id"] for e in employees], [1, 2, 3])

    @patch('employee_repository.requests.get')
    def test_error_handling(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        repo = EmployeeRepository("http://fakeapi.com/employees")
        with self.assertRaises(Exception):
            repo.get_employees()

if __name__ == "_main_":
    unittest.main()