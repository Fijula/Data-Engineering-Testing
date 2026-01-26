import pytest
import pandas as pd

@pytest.mark.data_quality
class TestIdempotency:

    # Same run → same result
    def test_same_run_same_result(self):
        run1 = pd.DataFrame({
            "id": [1, 2, 3],
            "value": [100, 200, 300]
        })

        run2 = pd.DataFrame({
            "id": [1, 2, 3],
            "value": [100, 200, 300]
        })

        assert run1.equals(run2)

    #  Retry should not create duplicates
    def test_no_duplicates_on_retry(self):
        existing = pd.DataFrame({
            "id": [1, 2, 3],
            "value": [100, 200, 300]
        })

        retry_data = pd.DataFrame({
            "id": [3, 4],
            "value": [300, 400]
        })

        final = pd.concat([existing, retry_data]) \
                  .drop_duplicates("id", keep="last")

        assert final["id"].is_unique
        assert len(final) == 4

    #Update replaces old value
    def test_update_overwrites_old_value(self):
        data = pd.DataFrame({
            "id": [1, 2],
            "value": [100, 200]
        })

        update = pd.DataFrame({
            "id": [2],
            "value": [250]
        })

        result = pd.concat([data, update]) \
                   .drop_duplicates("id", keep="last")

        assert result[result["id"] == 2]["value"].iloc[0] == 250
