class RiskManager:
    def __init__(self, max_qty):
        self.max_qty = max_qty
        self.in_position = False

    def can_open(self, signal):
        if self.in_position:
            return False
        return signal in ("LONG", "SHORT")

    def on_open(self):
        self.in_position = True

    def on_close(self):
        self.in_position = False
