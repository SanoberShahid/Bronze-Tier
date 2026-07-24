import json
import requests

class JSONRPCClient:
    def __init__(self, url: str):
        self.url = url

    def call(self, method: str, params: dict):
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }
        response = requests.post(self.url, json=payload)
        return response.json()
