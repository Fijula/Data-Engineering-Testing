"""
Shared pytest fixtures and configuration
"""
import os
import pytest
from pathlib import Path


@pytest.fixture(scope="session")
def airflow_home():
    """Get Airflow home directory"""
    return os.environ.get('AIRFLOW_HOME', '/opt/airflow')


@pytest.fixture(scope="session")
def dags_folder():
    """Get DAGs folder path"""
    return Path(__file__).parent.parent / 'dags'


@pytest.fixture(scope="session")
def test_data_folder():
    """Get test data folder"""
    test_data = Path(__file__).parent / 'test_data'
    test_data.mkdir(exist_ok=True)
    return test_data

#before each test, check if docker-compose is available
@pytest.fixture(scope="function")
def docker_compose_available():
    """Check if docker-compose is available"""
    import subprocess
    try:
        result = subprocess.run(
            ['docker', 'compose', 'version'],
            capture_output=True,
            timeout=5
        )
        return result.returncode == 0
    except Exception:
        return False


@pytest.fixture(scope="session")
def airflow_db_connection():
    """Get Airflow database connection string"""
    return os.environ.get(
        'AIRFLOW__DATABASE__SQL_ALCHEMY_CONN',
        'postgresql+psycopg2://airflow:airflow@postgres:5432/airflow'
    )


def pytest_configure(config):
    """Configure pytest with custom settings"""
    # Register custom markers
    config.addinivalue_line(
        "markers", "requires_airflow: mark test as requiring Airflow environment"
    )
    config.addinivalue_line(
        "markers", "requires_docker: mark test as requiring Docker"
    )


def pytest_collection_modifyitems(config, items):
    """Modify test collection based on markers and conditions"""
    # Skip infrastructure tests if docker is not available
    import subprocess
    try:
        subprocess.run(
            ['docker', 'compose', 'version'],
            capture_output=True,
            timeout=5,
            check=True
        )
        docker_available = True
    except Exception:
        docker_available = False
    
    skip_docker = pytest.mark.skip(reason="Docker Compose not available")
    
    for item in items:
        if "infrastructure" in item.keywords and not docker_available:
            item.add_marker(skip_docker)
        
        if "chaos" in item.keywords:
            # Add warning for chaos tests
            item.add_marker(
                pytest.mark.filterwarnings("ignore:.*:UserWarning")
            )
