import requests
import time
import hmac
import hashlib
import json

class BingXAPI:
    BASE = "https://api.bingx.com/api/v1"

    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret

    def _sign(self, params):
        query_string = "&".join([f"{k}={v}" for k,v in sorted(params.items())])
        signature = hmac.new(self.api_secret.encode(), query_string.encode(), hashlib.sha256).hexdigest()
        return signature

    def place_order(self, symbol, side, quantity, price=None, order_type="MARKET"):
        endpoint = f"{self.BASE}/order"
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }
        if price:
            params["price"] = price
        params["signature"] = self._sign(params)
        headers = {"X-API-KEY": self.api_key}
        response = requests.post(endpoint, headers=headers, data=params)
        return response.json()

    def get_balance(self, asset="USDT"):
        endpoint = f"{self.BASE}/account"
        params = {"timestamp": int(time.time()*1000)}
        params["signature"] = self._sign(params)
        headers = {"X-API-KEY": self.api_key}
        response = requests.get(endpoint, headers=headers, params=params)
        return response.json()
