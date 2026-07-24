from .revenue_tracker import RevenueTracker
from .expense_tracker import ExpenseTracker
from .subscription_tracker import SubscriptionTracker

class BusinessMetrics:
    def __init__(self, revenue_tracker: RevenueTracker, expense_tracker: ExpenseTracker, subscription_tracker: SubscriptionTracker):
        self.revenue_tracker = revenue_tracker
        self.expense_tracker = expense_tracker
        self.subscription_tracker = subscription_tracker

    def get_total_revenue(self) -> float:
        return sum(t.amount for t in self.revenue_tracker.get_transactions())

    def get_total_expenses(self) -> float:
        return sum(t.amount for t in self.expense_tracker.get_transactions())

    def get_net_profit(self) -> float:
        return self.get_total_revenue() - self.get_total_expenses()
