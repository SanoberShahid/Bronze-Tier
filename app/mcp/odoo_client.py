from .jsonrpc import JSONRPCClient

class OdooClient:
    def __init__(self, url: str, db: str, user: str, password: str):
        self.client = JSONRPCClient(url)
        self.db = db
        self.user = user
        self.password = password
        self.uid = None

    def login(self):
        # Implementation of Odoo login
        pass
