import torch
import torch.nn as nn
from xgboost import XGBRegressor

class OnlineLearner:
    def __init__(self):
        self.lstm=LSTMModel()
        self.transformer=TransformerModel()
        self.xgb=XGBRegressor()
        self.criterion=nn.MSELoss()
        self.lstm_opt=torch.optim.Adam(self.lstm.parameters(),lr=0.01)
        self.transformer_opt=torch.optim.Adam(self.transformer.parameters(),lr=0.01)
    def load_models(self):
        # возвращаем список моделей для ensemble
        return [self.lstm,self.transformer,self.xgb]
    def online_update(self,price,signal):
        x=torch.tensor([price],dtype=torch.float32)
        y=torch.tensor([price],dtype=torch.float32)
        # LSTM
        self.lstm_opt.zero_grad()
        out=self.lstm(x)
        loss=self.criterion(out,y)
        loss.backward()
        self.lstm_opt.step()
        # Transformer
        self.transformer_opt.zero_grad()
        out=self.transformer(x)
        loss=self.criterion(out,y)
        loss.backward()
        self.transformer_opt.step()
        # XGB incremental fit
        try:
            self.xgb.fit([[price]],[price])
        except:
            self.xgb=XGBRegressor()
            self.xgb.fit([[price]],[price])

class LSTMModel(nn.Module):
    def __init__(self,input_size=1,hidden_size=16):
        super().__init__()
        self.lstm=nn.LSTM(input_size,hidden_size,batch_first=True)
        self.linear=nn.Linear(hidden_size,1)
    def forward(self,x):
        if x.dim()==1:
            x=x.unsqueeze(0).unsqueeze(-1)
        elif x.dim()==2:
            x=x.unsqueeze(0)
        out,_=self.lstm(x)
        return self.linear(out[:,-1,:])

class TransformerModel(nn.Module):
    def __init__(self,input_size=1,hidden_size=16,nhead=2):
        super().__init__()
        self.embedding=nn.Linear(input_size,hidden_size)
        self.transformer=nn.TransformerEncoder(
            nn.TransformerEncoderLayer(d_model=hidden_size,nhead=nhead,batch_first=True),
            num_layers=1
        )
        self.linear=nn.Linear(hidden_size,1)
    def forward(self,x):
        if x.dim()==1:
            x=x.unsqueeze(0).unsqueeze(-1)
        elif x.dim()==2:
            x=x.unsqueeze(0)
        x=self.embedding(x)
        out=self.transformer(x)
        return self.linear(out[:,-1,:])
