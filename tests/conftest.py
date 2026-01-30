import pytest
from pathlib import Path

@pytest.fixture(scope="session")
def ensure_run():
    """
    Path to the directory where ML pipeline outputs are written.
    Adjust this if your output directory name is different.
    """
    return Path(".")
