import pytest
import pandas as pd

@pytest.mark.data_quality
class TestOutputValidation:

    @pytest.fixture
    def output_data(self):
        return pd.DataFrame({
            "id": [1, 2, 3],
            "name": ["Alice", "Bob", "Charlie"],
            "value": [100, 200, 300],
            "created_at": pd.to_datetime([
                "2024-01-01",
                "2024-01-02",
                "2024-01-03"
            ])
        })

    # Schema check
    def test_schema(self, output_data):
        assert list(output_data.columns) == ["id", "name", "value", "created_at"]

    # No nulls in important columns
    def test_no_nulls(self, output_data):
        assert output_data[["id", "name", "created_at"]].isnull().sum().sum() == 0

    #    IDs must be unique
    def test_unique_ids(self, output_data):
        assert output_data["id"].is_unique

    #  Values must be positive
    def test_value_positive(self, output_data):
        assert (output_data["value"] > 0).all()

    #  Data should not be from the future
    def test_no_future_dates(self, output_data):
        assert output_data["created_at"].max() <= pd.Timestamp.now()
