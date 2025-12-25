import numpy as np

def create_windows(data, window_size):
    X = []
    y = []

    for i in range(window_size, len(data)):
        X.append(data[i - window_size:i])
        y.append(data[i][0])

    return np.array(X), np.array(y)
