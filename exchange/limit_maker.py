from core.logger import logger

class LimitMaker:
    def __init__(self,exchange,symbol,qty):
        self.exchange=exchange
        self.symbol=symbol
        self.qty=qty
        self.active_order=None
    def place(self,signal,bid,ask):
        if signal=="LONG":
            r=self.exchange.limit_order(
                symbol=self.symbol,
                side="BUY",
                qty=self.qty,
                price=round(bid,2)
            )
        elif signal=="SHORT":
            r=self.exchange.limit_order(
                symbol=self.symbol,
                side="SELL",
                qty=self.qty,
                price=round(ask,2)
            )
        else:
            return
        self.active_order=r
        logger.info(f"LIMIT {signal} {bid}/{ask}")
    def close(self,side):
        self.exchange.market_order(
            symbol=self.symbol,
            side=side,
            qty=self.qty,
            reduce_only=True
        )
        self.active_order=None
