import threading

class MarketCache:
    def __init__(self):
        self.lock = threading.Lock()
        self.prices = {}
        self.volumes = {}
        self.last_update = {}

    def update(self, symbol, price, volume, ts):
        with self.lock:
            self.prices[symbol] = price
            self.volumes[symbol] = volume
            self.last_update[symbol] = ts

    def get_price(self, symbol):
        with self.lock:
            return self.prices.get(symbol)

    def snapshot(self):
        with self.lock:
            return dict(self.prices)
