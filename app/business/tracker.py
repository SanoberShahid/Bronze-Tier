from typing import List
from .models import Transaction

class BusinessTracker:
    def __init__(self):
        self.transactions: List[Transaction] = []

    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)
    
    def get_transactions(self) -> List[Transaction]:
        return self.transactions
