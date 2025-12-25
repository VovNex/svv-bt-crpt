def position_size(balance, risk_pct, stop_distance):
    risk_amount = balance * risk_pct
    if stop_distance <= 0:
        return 0
    return risk_amount / stop_distance
