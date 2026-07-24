from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional

class TransactionType(Enum):
    REVENUE = "REVENUE"
    EXPENSE = "EXPENSE"

@dataclass
class Transaction:
    id: str
    amount: float
    category: str
    date: datetime
    description: str
    type: TransactionType
    client_id: Optional[str] = None

@dataclass
class Subscription:
    id: str
    name: str
    amount: float
    billing_cycle: str  # 'monthly', 'yearly'
    next_billing_date: datetime
