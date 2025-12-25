import time

class TradeLoop:
    def __init__(self, interval_sec):
        self.interval = interval_sec
        self.running = True

    def start(self, callback):
        while self.running:
            start = time.time()
            callback()
            elapsed = time.time() - start
            sleep_time = max(0, self.interval - elapsed)
            time.sleep(sleep_time)

    def stop(self):
        self.running = False
