from app.business.models import Transaction, TransactionType
from app.business.revenue_tracker import RevenueTracker
from app.business.expense_tracker import ExpenseTracker
from app.business.subscription_tracker import SubscriptionTracker
from app.business.business_metrics import BusinessMetrics
from datetime import datetime

def test_bi_logic():
    rev_tracker = RevenueTracker()
    exp_tracker = ExpenseTracker()
    sub_tracker = SubscriptionTracker()
    
    rev_tracker.add_revenue(Transaction("1", 100.0, "Service", datetime.now(), "Project A", TransactionType.REVENUE))
    exp_tracker.add_expense(Transaction("2", 50.0, "Cloud", datetime.now(), "AWS", TransactionType.EXPENSE))
    
    metrics = BusinessMetrics(rev_tracker, exp_tracker, sub_tracker)
    
    assert metrics.get_total_revenue() == 100.0
    assert metrics.get_total_expenses() == 50.0
    assert metrics.get_net_profit() == 50.0
    print("BI tests passed.")
