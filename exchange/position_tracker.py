class PositionTracker:
    def __init__(self):
        self.side=None
        self.entry=None
        self.qty=0
        self.pnl=0.0
    def open(self,side,price,qty):
        self.side=side
        self.entry=price
        self.qty=qty
    def update_pnl(self,price):
        if self.side=="LONG":
            self.pnl=(price-self.entry)*self.qty
        elif self.side=="SHORT":
            self.pnl=(self.entry-price)*self.qty
    def close(self):
        self.side=None
        self.entry=None
        self.qty=0
