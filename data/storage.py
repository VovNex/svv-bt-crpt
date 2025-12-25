import numpy as np
from sklearn.preprocessing import MinMaxScaler

class DataScaler:
    def __init__(self):
        self.scaler = MinMaxScaler()

    def fit_transform(self, data):
        return self.scaler.fit_transform(data)

    def transform(self, data):
        return self.scaler.transform(data)

    def inverse(self, data):
        return self.scaler.inverse_transform(data)
