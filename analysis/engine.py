from analysis.signal import trade_signal

class TradingEngine:
    def __init__(self, min_edge_pct=0.15):
        self.min_edge_pct = min_edge_pct

    def decide(self, current_price, predicted_price):
        edge = (predicted_price - current_price) / current_price * 100

        if edge > self.min_edge_pct:
            return "LONG", edge
        if edge < -self.min_edge_pct:
            return "SHORT", edge
        return "HOLD", edge
