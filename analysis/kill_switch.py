import time
from core.logger import logger

class KillSwitch:
    def __init__(self, max_drawdown=0.05, max_latency=2.0):
        self.max_drawdown = max_drawdown
        self.max_latency = max_latency
        self.high_water_mark = None

    def check_drawdown(self, pnl):
        if self.high_water_mark is None:
            self.high_water_mark = pnl
        else:
            self.high_water_mark = max(self.high_water_mark, pnl)
        drawdown = (self.high_water_mark - pnl)/max(self.high_water_mark,1)
        if drawdown > self.max_drawdown:
            logger.warning(f"KillSwitch triggered: drawdown {drawdown*100:.2f}%")
            return True
        return False

    def check_latency(self, last_update, now):
        latency = now - last_update
        if latency > self.max_latency:
            logger.warning(f"KillSwitch triggered: latency {latency:.2f}s")
            return True
        return False
