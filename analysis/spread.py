class SpreadModel:
    def __init__(self, base_spread_pct=0.02):
        self.base_spread_pct=base_spread_pct
    def prices(self, mid_price, signal):
        spread=mid_price*self.base_spread_pct/100
        if signal=="LONG":
            return mid_price-spread,mid_price+spread*2
        if signal=="SHORT":
            return mid_price+spread,mid_price-spread*2
        return None,None
