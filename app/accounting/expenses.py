from typing import List, Dict

class ExpenseTracker:
    def __init__(self):
        self.expense_data: List[Dict] = []

    def add_expense(self, amount: float, category: str, date: str):
        self.expense_data.append({"amount": amount, "category": category, "date": date})

    def get_total_expenses(self) -> float:
        return sum(item['amount'] for item in self.expense_data)
