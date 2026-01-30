# MLModelsTraining – QA & Tests

This repo trains and evaluates a churn prediction model and logs to MLflow. Below is a concise QA plan and how to run the tests reliably.

## Quick Start
- Create a virtualenv and install test deps:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-test.txt
```

- Generate artifacts and run tests:

```bash
python ml_training_lab.py
python -m pytest -v
```

- Coverage (ensure you use the same interpreter as training):

```bash
python -m pytest --cov
```

- MLflow UI:

```bash
mlflow ui
```
Open http://localhost:5000

## Environment Consistency
- Artifacts like `best_model_*.pkl` and `scaler.pkl` are pickled with your current scikit-learn version. Running tests with a different interpreter/version can raise unpickle errors (e.g., `AttributeError` in `predict_proba`).
- To avoid mismatch:
	- Run training and tests using the same interpreter (`python -m pytest ...`).
	- Or re-run `ml_training_lab.py` with the interpreter you use for tests so artifacts match.

## Test Suite Overview
- [tests/test_artifacts.py](tests/test_artifacts.py): Verifies essential artifacts exist.
- [tests/test_features.py](tests/test_features.py): Ensures `feature_list.csv` matches `processed_data.csv` columns.
- [tests/test_mlflow.py](tests/test_mlflow.py): Checks `mlruns` exists and has runs.
- [tests/test_model_inference.py](tests/test_model_inference.py): Validates `predict` and `predict_proba` outputs.
- [tests/test_reproducibility.py](tests/test_reproducibility.py): Confirms deterministic predictions.

## QA Strategy (Summary)
- Data QA: schema, missing value handling, duplicates, stratified splits.
- Feature QA: feature list/processed data alignment.
- Training QA: successful run and model creation within reasonable time.
- Model QA: valid predictions and probabilities.
- Tracking QA: MLflow experiment and run recorded.

See [QA_TEST_PLAN.md](QA_TEST_PLAN.md) for details.

