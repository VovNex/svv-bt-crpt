import numpy as np
from sklearn.ensemble import IsolationForest

def detect_anomalies(series):
    model = IsolationForest(contamination=0.01)
    preds = model.fit_predict(series.values.reshape(-1,1))
    return preds
