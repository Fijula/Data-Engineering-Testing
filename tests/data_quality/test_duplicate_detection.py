import pytest
import pandas as pd


@pytest.mark.data_quality
class TestDuplicateDetection:

    # Reusable test data (pytest will provide this automatically)
    @pytest.fixture
    def sample_data(self):
        return pd.DataFrame({
            "id": [1, 2, 2, 3],
            "value": [100, 200, 200, 300]
        })

    # Primary key must be unique
    def test_no_duplicate_ids(self):
        data = pd.DataFrame({
            "id": [1, 2, 3, 4],
            "value": [10, 20, 30, 40]
        })

        assert data["id"].is_unique

    # Detect duplicates when they exist
    def test_detect_duplicates(self, sample_data):
        duplicates = sample_data[sample_data.duplicated("id")]

        assert len(duplicates) == 1

    # Remove duplicates (keep first)
    def test_remove_duplicates(self, sample_data):
        cleaned = sample_data.drop_duplicates("id")

        assert cleaned["id"].is_unique
        assert len(cleaned) == 3

    # Prevent duplicate insert
    def test_prevent_duplicate_insert(self):
        existing_ids = {1, 2, 3}
        new_ids = [3, 4, 5]

        to_insert = [i for i in new_ids if i not in existing_ids]

        assert to_insert == [4, 5]
