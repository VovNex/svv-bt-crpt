def trade_signal(predicted, current):
    if predicted > current * 1.002:
        return "LONG"
    if predicted < current * 0.998:
        return "SHORT"
    return "HOLD"
