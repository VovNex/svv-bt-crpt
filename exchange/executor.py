from core.logger import logger


class ExecutionEngine:
    def __init__(self, exchange, risk, symbol, qty):
        self.exchange = exchange
        self.risk = risk
        self.symbol = symbol
        self.qty = qty

    def execute(self, signal):
        if not self.risk.can_open(signal):
            return

        side = "BUY" if signal == "LONG" else "SELL"

        r = self.exchange.market_order(
            symbol=self.symbol,
            side=side,
            qty=self.qty
        )

        if r:
            logger.info(f"EXECUTED {signal} {self.qty}")
            self.risk.on_open()
