import numpy as np

class CorrelationEngine:
    def rolling_corr(self, series_a, series_b, window=50):
        if len(series_a) < window or len(series_b) < window:
            return 0.0

        a = np.array(series_a[-window:])
        b = np.array(series_b[-window:])

        if np.std(a) == 0 or np.std(b) == 0:
            return 0.0

        return float(np.corrcoef(a, b)[0, 1])
