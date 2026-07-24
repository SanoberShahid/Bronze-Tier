from typing import List
from .models import Subscription

class SubscriptionTracker:
    def __init__(self):
        self.subscriptions: List[Subscription] = []

    def add_subscription(self, subscription: Subscription):
        self.subscriptions.append(subscription)

    def get_subscriptions(self) -> List[Subscription]:
        return self.subscriptions
