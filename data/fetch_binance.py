import pandas as pd
from binance.client import Client

class BinanceFetcher:
    def __init__(self, api_key=None, api_secret=None):
        self.client = Client(api_key, api_secret)

    def get_klines(self, symbol, interval, limit):
        klines = self.client.get_klines(symbol=symbol, interval=interval, limit=limit)
        df = pd.DataFrame(klines, columns=[
            "time","open","high","low","close","volume",
            "close_time","qav","trades","taker_base",
            "taker_quote","ignore"
        ])
        df["time"] = pd.to_datetime(df["time"], unit="ms")
        df = df.astype({"open":float,"high":float,"low":float,"close":float,"volume":float})
        return df[["time","open","high","low","close","volume"]]
