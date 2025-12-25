import torch
import numpy as np

def multi_step_forecast(model, last_window, scaler, steps):
    model.eval()
    preds = []

    window = last_window.clone()

    with torch.no_grad():
        for _ in range(steps):
            pred_scaled = model(window.unsqueeze(0)).item()
            dummy = np.zeros((1, window.shape[1]))
            dummy[0][0] = pred_scaled
            pred_price = scaler.inverse(dummy)[0][0]
            preds.append(pred_price)

            # сдвигаем окно
            new_row = window.clone()
            new_row[:-1] = window[1:]
            new_row[-1] = pred_scaled
            window = new_row

    return preds
