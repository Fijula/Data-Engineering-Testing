import pytest
import subprocess


@pytest.mark.infrastructure
class TestInfrastructureHealth:
    """
    Very basic infrastructure checks.
    These tests only verify that required services are running.
    """

    def get_service_state(self, service_name: str) -> str:
        """
        Returns the state of a docker-compose service.
        Example: running / exited / stopped
        """
        result = subprocess.run(
            ["docker", "compose", "ps", service_name],
            capture_output=True,
            text=True
        )

        if "running" in result.stdout.lower():
            return "running"

        return "not_running"

    def test_postgres_is_running(self):
        state = self.get_service_state("postgres")
        assert state == "running"

    def test_airflow_scheduler_is_running(self):
        state = self.get_service_state("airflow-scheduler")
        assert state == "running"

    def test_airflow_webserver_is_running(self):
        state = self.get_service_state("airflow-webserver")
        assert state == "running"
