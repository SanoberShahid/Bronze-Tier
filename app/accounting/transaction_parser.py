import csv
from datetime import datetime
from typing import List, Dict

class TransactionParser:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def parse(self) -> List[Dict]:
        transactions = []
        with open(self.file_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Add validation logic
                transactions.append({
                    "date": datetime.strptime(row['date'], '%Y-%m-%d'),
                    "amount": float(row['amount']),
                    "category": row['category'],
                    "description": row['description']
                })
        return transactions
