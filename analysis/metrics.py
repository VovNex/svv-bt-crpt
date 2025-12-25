import numpy as np

EPSILON = 1e-8

def rmse(y_true, y_pred):
    return np.sqrt(np.mean((y_true - y_pred) ** 2))

def mae(y_true, y_pred):
    return np.mean(np.abs(y_true - y_pred))

def mape(y_true, y_pred):
    denom = np.where(np.abs(y_true) < EPSILON, EPSILON, y_true)
    return np.mean(np.abs((y_true - y_pred) / denom)) * 100
