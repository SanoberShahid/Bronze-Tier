class Invoice:
    def __init__(self, client):
        self.client = client

    def get_invoice(self, invoice_id: int):
        return self.client.client.call('execute_kw', {'model': 'account.move', 'method': 'read', 'args': [[invoice_id]]})
