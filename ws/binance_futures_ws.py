import json
import websocket
import threading
import time

from core.logger import logger

BINANCE_FUTURES_WS = "wss://fstream.binance.com/stream"


class BinanceFuturesWS:
    def __init__(self, cache, symbols):
        self.cache = cache
        self.symbols = symbols
        self.ws = None

    def _on_message(self, ws, message):
        try:
            data = json.loads(message)
            payload = data.get("data", {})

            symbol = payload.get("s")
            price = float(payload.get("c"))
            volume = float(payload.get("v"))
            ts = payload.get("E")

            self.cache.update(symbol, price, volume, ts)

        except Exception as e:
            logger.warning(f"WS parse error: {e}")

    def _on_error(self, ws, error):
        logger.warning(f"WS error: {error}")

    def _on_close(self, ws):
        logger.warning("WS closed, reconnecting...")
        time.sleep(2)
        self.start()

    def start(self):
        streams = "/".join(
            f"{s.lower()}@ticker" for s in self.symbols
        )
        url = f"{BINANCE_FUTURES_WS}?streams={streams}"

        self.ws = websocket.WebSocketApp(
            url,
            on_message=self._on_message,
            on_error=self._on_error,
            on_close=lambda ws: self._on_close(ws)
        )

        threading.Thread(
            target=self.ws.run_forever,
            daemon=True
        ).start()

        logger.info("Binance Futures WS started")
