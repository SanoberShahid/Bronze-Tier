from .subscription_tracker import SubscriptionTracker
from .expense_tracker import ExpenseTracker

class AuditEngine:
    def __init__(self, sub_tracker: SubscriptionTracker, exp_tracker: ExpenseTracker):
        self.sub_tracker = sub_tracker
        self.exp_tracker = exp_tracker

    def run_audit(self) -> str:
        report = "# Business Audit Report\n\n"
        
        # Detection logic
        issues = []
        
        # Unused/Inactive subscriptions
        subs = self.sub_tracker.get_subscriptions()
        if not subs:
            issues.append("- No active subscriptions detected.")
            
        # Expenses/Software detection
        expenses = self.exp_tracker.get_transactions()
        if len(expenses) > 10:
            issues.append("- High volume of expenses: potential duplicate software subscriptions.")
            
        if not issues:
            report += "No audit issues detected."
        else:
            report += "## Detected Issues\n" + "\n".join(issues)
            
        return report
