# simple test - not full unit test yet
import unittest
from expense_tracker.service_layer.expense_service import ExpenseService

class TestExpense(unittest.TestCase):
    def test_add(self):
        service = ExpenseService("file")
        service.add_expense("10.00", "food", "2026-01-01")
        self.assertTrue(len(service.expenses) > 0)

if __name__ == "__main__":
    unittest.main()
