import pickle
import pandas as pd
import numpy as np
from pathlib import Path

"""
Test that model predictions are reproducible.
Loads the scaler and model from the ensure_run path,
and checks that predictions on the same input data
are consistent across multiple calls."""
def test_model_predictions_are_deterministic(ensure_run: Path):
    with open(ensure_run / "scaler.pkl", "rb") as f:
        scaler = pickle.load(f)

    model_path = next(ensure_run.glob("best_model_*.pkl"))
    with open(model_path, "rb") as f:
        model = pickle.load(f)

    df = pd.read_csv(ensure_run / "processed_data.csv")
    X = df.drop(columns=["churn"]).head(5)
    X_scaled = scaler.transform(X)

    pred1 = model.predict(X_scaled)
    pred2 = model.predict(X_scaled)

    assert np.array_equal(pred1, pred2), "Model predictions are not deterministic"
