import pandas as pd
from pathlib import Path

"""
Compare the feature list file with the columns in the processed data.
Loads 'feature_list.csv' and 'processed_data.csv' from the ensure_run path.
Asserts that the features listed in 'feature_list.csv' match the columns
in 'processed_data.csv', excluding the target column 'churn'.
"""
def test_feature_list_matches_processed_data(ensure_run: Path):
    df = pd.read_csv(ensure_run / "processed_data.csv")
    features_in_data = [c for c in df.columns if c != "churn"]

    feature_list = pd.read_csv(ensure_run / "feature_list.csv")
    features_from_file = feature_list["feature_name"].tolist()

    assert features_in_data == features_from_file, (
        "Feature list does not match processed data columns"
    )
