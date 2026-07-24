from .tracker import BusinessTracker
from .models import Transaction, TransactionType

class ExpenseTracker(BusinessTracker):
    def add_expense(self, transaction: Transaction):
        if transaction.type != TransactionType.EXPENSE:
            raise ValueError("Transaction must be of type EXPENSE")
        self.add_transaction(transaction)
