class AuditEngine:
    def __init__(self, revenue_tracker, expense_tracker):
        self.revenue_tracker = revenue_tracker
        self.expense_tracker = expense_tracker

    def run_audit(self) -> str:
        revenue = self.revenue_tracker.get_total_revenue()
        expenses = self.expense_tracker.get_total_expenses()
        if expenses > revenue:
            return "WARNING: Expenses exceed revenue."
        return "Audit passed: Business health is stable."
