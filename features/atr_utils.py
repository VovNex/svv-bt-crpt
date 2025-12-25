import pandas as pd

def calculate_atr(df, period=14):
    high = df["high"]
    low = df["low"]
    close = df["close"]

    tr = pd.concat([
        high - low,
        (high - close.shift()).abs(),
        (low - close.shift()).abs()
    ], axis=1).max(axis=1)

    atr = tr.rolling(period).mean()
    return atr

def take_stop_prices(current_price, atr, multiplier=1.5):
    take = current_price + atr * multiplier
    stop = current_price - atr * multiplier
    return take, stop
