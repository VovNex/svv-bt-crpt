import time
import hmac
import hashlib
import requests

from core.logger import logger


class BingXFutures:
    BASE = "https://open-api.bingx.com"

    def __init__(self, api_key, secret):
        self.api_key = api_key
        self.secret = secret

    def _sign(self, params: dict) -> str:
        query = "&".join(f"{k}={params[k]}" for k in sorted(params))
        return hmac.new(
            self.secret.encode(),
            query.encode(),
            hashlib.sha256
        ).hexdigest()

    def _request(self, method, path, params):
        params["timestamp"] = int(time.time() * 1000)
        params["signature"] = self._sign(params)

        headers = {
            "X-BX-APIKEY": self.api_key
        }

        url = self.BASE + path

        try:
            r = requests.request(
                method,
                url,
                params=params if method == "GET" else None,
                data=params if method != "GET" else None,
                headers=headers,
                timeout=5
            )
            return r.json()
        except Exception as e:
            logger.warning(f"BingX request error: {e}")
            return None

    # ---------- ORDERS ----------

    def market_order(self, symbol, side, qty, reduce_only=False):
        return self._request(
            "POST",
            "/openApi/swap/v2/trade/order",
            {
                "symbol": symbol,
                "side": side,
                "type": "MARKET",
                "quantity": qty,
                "reduceOnly": reduce_only
            }
        )

    def limit_order(self, symbol, side, qty, price, reduce_only=False):
        return self._request(
            "POST",
            "/openApi/swap/v2/trade/order",
            {
                "symbol": symbol,
                "side": side,
                "type": "LIMIT",
                "price": price,
                "quantity": qty,
                "timeInForce": "GTC",
                "reduceOnly": reduce_only
            }
        )

    def position(self, symbol):
        return self._request(
            "GET",
            "/openApi/swap/v2/user/positions",
            {"symbol": symbol}
        )
