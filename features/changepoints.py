import ruptures as rpt

def detect_changepoints(series):
    algo = rpt.Pelt(model="rbf").fit(series.values)
    return algo.predict(pen=10)
