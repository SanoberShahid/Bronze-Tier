from .business_metrics import BusinessMetrics

class KpiAggregator:
    def __init__(self, metrics: BusinessMetrics):
        self.metrics = metrics

    def get_weekly_kpis(self) -> dict:
        revenue = self.metrics.get_total_revenue()
        profit = self.metrics.get_net_profit()
        
        return {
            "revenue": revenue,
            "profit_margin": (profit / revenue) if revenue > 0 else 0
        }
