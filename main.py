import asyncio
import threading
from datetime import datetime
import torch
import numpy as np
from web.app import create_app

class BotState:
    def __init__(self):
        self.price=0.0
        self.signal="HOLD"
        self.pnl=0.0
        self.correlation=0.0
        self.ensemble=0.0
        self.last_update=datetime.utcnow().isoformat()

class OnlineLearner:
    def __init__(self):
        self.lstm_model=torch.nn.Linear(1,1)
        self.transformer_model=torch.nn.Linear(1,1)
        self.xgb_model=None  # XGB загружается отдельно

    def predict(self, price):
        x=torch.tensor([[price]],dtype=torch.float32)
        lstm_pred=self.lstm_model(x).item()
        transformer_pred=self.transformer_model(x).item()
        xgb_pred=self.xgb_model.predict([[price]])[0] if self.xgb_model else 0.0
        return (lstm_pred+transformer_pred+xgb_pred)/3

    def load_models(self):
        # Загружаем обученные модели LSTM/Transformer/XGB
        pass

class TradingBot:
    def __init__(self):
        self.state=BotState()
        self.symbols=["BTCUSDT","ETHUSDT"]
        self.selected_symbol=self.symbols[0]
        self.learner=OnlineLearner()
        self.learner.load_models()
        self.app=None

    def ensemble_predict(self,price):
        return self.learner.predict(price)

    async def trade_loop(self):
        while True:
            try:
                price=np.random.rand()*100000  # заглушка, заменить на реальную цену из WS/API
                self.state.price=price
                ensemble=self.ensemble_predict(price)
                self.state.ensemble=ensemble
                if ensemble>price*1.001:
                    signal="LONG"
                elif ensemble<price*0.999:
                    signal="SHORT"
                else:
                    signal="HOLD"
                self.state.signal=signal
                self.state.last_update=datetime.utcnow().isoformat()
                print(f"{signal} {self.selected_symbol} price={price:.2f} ensemble={ensemble:.2f}")
                await asyncio.sleep(1)
            except Exception as e:
                print(f"trade_loop error: {e}")
                await asyncio.sleep(1)

    def start_bot(self):
        try:
            self.app=create_app(self.state,self.symbols)
            loop=asyncio.get_event_loop()
            loop.create_task(self.trade_loop())
            self.app.run(host="0.0.0.0",port=8000)
        except Exception as e:
            print(f"Ошибка запуска бота: {e}")

if __name__=="__main__":
    bot=TradingBot()
    bot.start_bot()
