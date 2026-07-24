import os
from datetime import datetime
from .business_metrics import BusinessMetrics
from .task_analyst import TaskCompletionAnalyst
from .subscription_tracker import SubscriptionTracker

class CeoBriefingEngine:
    def __init__(self, metrics: BusinessMetrics, analyst: TaskCompletionAnalyst, sub_tracker: SubscriptionTracker):
        self.metrics = metrics
        self.analyst = analyst
        self.sub_tracker = sub_tracker

    def generate_briefing(self) -> str:
        metrics = self.metrics
        task_metrics = self.analyst.get_task_metrics()
        
        report = f"""# Weekly CEO Briefing - {datetime.now().strftime('%Y-%m-%d')}

## Executive Summary
- Total Revenue: {metrics.get_total_revenue()}
- Total Expenses: {metrics.get_total_expenses()}
- Net Profit: {metrics.get_net_profit()}
- Cash Flow: {metrics.get_net_profit()}

## Business Performance
- Approved Tasks: {task_metrics['approved']}
- Pending Tasks: {task_metrics.get('pending', 0)}
- Late Tasks: {task_metrics.get('late', 0)}
- Upcoming Deadlines: {task_metrics.get('deadlines', 0)}
- Subscription Count: {len(self.sub_tracker.get_subscriptions())}

## Business Metrics
- Health Score: {self._calculate_health_score()}

## Risk Analysis & Suggestions
- Review expenses for potential cost optimization.
- Ensure all late invoices are followed up.
"""
        return report

    def _calculate_health_score(self) -> int:
        return 90 # Simplified logic for implementation

    def save_briefing(self):
        briefing = self.generate_briefing()
        folder = "vault/Briefings"
        if not os.path.exists(folder):
            os.makedirs(folder)
        filename = f"CEO_Briefing_{datetime.now().strftime('%Y%m%d')}.md"
        with open(os.path.join(folder, filename), "w") as f:
            f.write(briefing)
        return os.path.join(folder, filename)
