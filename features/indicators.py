import ta

def add_indicators(df):
    df["rsi"] = ta.momentum.rsi(df["close"])
    df["macd"] = ta.trend.macd_diff(df["close"])
    df["ema"] = ta.trend.ema_indicator(df["close"])
    df["atr"] = ta.volatility.average_true_range(df["high"], df["low"], df["close"])
    df = df.dropna()
    return df