def ensemble_predict(preds, weights):
    total = 0.0
    weight_sum = 0.0

    for key, value in preds.items():
        w = weights.get(key, 0)
        total += value * w
        weight_sum += w

    if weight_sum == 0:
        return 0

    return total / weight_sum
