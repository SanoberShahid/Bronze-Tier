from .tracker import BusinessTracker
from .models import Transaction, TransactionType

class RevenueTracker(BusinessTracker):
    def add_revenue(self, transaction: Transaction):
        if transaction.type != TransactionType.REVENUE:
            raise ValueError("Transaction must be of type REVENUE")
        self.add_transaction(transaction)
