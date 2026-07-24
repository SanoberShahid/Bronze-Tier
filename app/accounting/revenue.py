from typing import List, Dict

class RevenueTracker:
    def __init__(self):
        self.revenue_data: List[Dict] = []

    def add_revenue(self, amount: float, category: str, date: str):
        self.revenue_data.append({"amount": amount, "category": category, "date": date})

    def get_total_revenue(self) -> float:
        return sum(item['amount'] for item in self.revenue_data)
