class Customer:
    def __init__(self, client):
        self.client = client

    def get_customer(self, customer_id: int):
        return self.client.client.call('execute_kw', {'model': 'res.partner', 'method': 'read', 'args': [[customer_id]]})
