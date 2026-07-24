from .business_metrics import BusinessMetrics
from .task_analyst import TaskCompletionAnalyst

class BiDashboardGenerator:
    def __init__(self, metrics: BusinessMetrics, analyst: TaskCompletionAnalyst):
        self.metrics = metrics
        self.analyst = analyst

    def generate_report(self) -> str:
        task_metrics = self.analyst.get_task_metrics()
        report = f"""# Business Intelligence Dashboard
## Financial Summary
- Total Revenue: {self.metrics.get_total_revenue()}
- Total Expenses: {self.metrics.get_total_expenses()}
- Net Profit: {self.metrics.get_net_profit()}

## Task Metrics
- Approved Tasks: {task_metrics['approved']}
- Rejected Tasks: {task_metrics['rejected']}
- Total Tasks: {task_metrics['total']}
"""
        return report
