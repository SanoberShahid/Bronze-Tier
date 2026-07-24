from typing import List, Dict

class SubscriptionDetector:
    def __init__(self, expense_tracker):
        self.expense_tracker = expense_tracker

    def detect_subscriptions(self) -> List[Dict]:
        # Simple detection based on category or frequency
        return [item for item in self.expense_tracker.expense_data if item['category'] == 'subscription']
