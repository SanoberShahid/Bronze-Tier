class OdooAuthManager:
    def __init__(self, url, db, username, password):
        self.url = url
        self.db = db
        self.username = username
        self.password = password
    
    def get_credentials(self):
        return self.url, self.db, self.username, self.password
