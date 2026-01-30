from pathlib import Path
"""
Check for the existence of MLflow logging artifacts.
Verifies that the 'mlruns' directory exists and contains at least one experiment
with at least one run."""

def test_mlflow_logging_exists(ensure_run: Path):
    mlruns = ensure_run / "mlruns"
    assert mlruns.exists(), "mlruns directory does not exist"

    experiment_dirs = [
        p for p in mlruns.iterdir()
        if p.is_dir() and p.name.isdigit()
    ]
    assert experiment_dirs, "No MLflow experiments found"

    has_run = False
    for exp in experiment_dirs:
        if any(p.is_dir() for p in exp.iterdir()):
            has_run = True
            break

    assert has_run, "No MLflow runs found"
