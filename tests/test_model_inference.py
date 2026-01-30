import pickle
import pandas as pd
import numpy as np
from pathlib import Path

"""
Test that the trained model can make predictions.
Loads the scaler and model from the ensure_run path,
scales a subset of the processed data, and checks that predictions
are made without errors and have the expected shape and value range."""
def test_model_can_predict(ensure_run: Path):
    scaler_path = ensure_run / "scaler.pkl"
    model_path = next(ensure_run.glob("best_model_*.pkl"))

    assert scaler_path.exists()
    assert model_path.exists()

    with open(scaler_path, "rb") as f:
        scaler = pickle.load(f)

    with open(model_path, "rb") as f:
        model = pickle.load(f)

    df = pd.read_csv(ensure_run / "processed_data.csv")
    X = df.drop(columns=["churn"]).head(10)

    X_scaled = scaler.transform(X)

    y_pred = model.predict(X_scaled)
    assert y_pred.shape == (10,)
    assert set(np.unique(y_pred)).issubset({0, 1})

    if hasattr(model, "predict_proba"):
        y_prob = model.predict_proba(X_scaled)[:, 1]
        assert y_prob.shape == (10,)
        assert (y_prob >= 0).all() and (y_prob <= 1).all()
