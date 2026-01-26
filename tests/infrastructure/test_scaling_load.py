import pytest
import subprocess


@pytest.mark.infrastructure
@pytest.mark.load
class TestInfrastructureScaling:
    """
    Lightweight checks to ensure Airflow is configured
    for parallelism and scaling.
    """
# run docker compose exec, run  airflow-webserver, run airflow config , get the values mentioned after get-value like section & Key ex: section: core  and key : executor
    def run_airflow_config(self, section: str, key: str) -> str:
        result = subprocess.run(
            [
                "docker", "compose", "exec", "-T",
                "airflow-webserver",
                "airflow", "config", "get-value",
                section, key
            ],
            capture_output=True, # Capture the output of the command
            text=True # Ensure output is string
        )
        return result.stdout.strip() # Return the output as string without extra spaces

    def test_executor_is_not_sequential(self):
        executor = self.run_airflow_config("core", "executor")
        assert executor != "SequentialExecutor"

    def test_parallelism_is_reasonable(self):
        parallelism = int(self.run_airflow_config("core", "parallelism"))
        assert parallelism > 0
        assert parallelism <= 100

    def test_database_pool_size(self):
        pool_size = int(
            self.run_airflow_config("database", "sql_alchemy_pool_size")
        )
        assert pool_size >= 5
        assert pool_size <= 50
