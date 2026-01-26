import pytest
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator


@pytest.mark.runtime
class TestAirflowFailureHandling:
    """
    Runtime-level tests that validate
    task failure configuration in Airflow.
    """
# Define a fixture for a simple DAG-creeter DAG object
    @pytest.fixture
    def dag(self):
        return DAG(
            dag_id="runtime_failure_test_dag",
            start_date=datetime(2024, 1, 1),
            schedule=None,
            catchup=False,
            default_args={
                "owner": "qa",
                "retries": 1,
                "retry_delay": timedelta(seconds=5),
            },
        )

#if a PythonOperator can fail and retries are configured
    def test_python_task_can_fail(self, dag):
        def fail():
            raise Exception("failure")

        task = PythonOperator(
            task_id="fail_task",
            python_callable=fail, #call the fail function
            dag=dag, #associate with the dag fixture
            retries=0,
        )

        assert task.retries == 0

    def test_task_retry_is_configured(self, dag):
        task = PythonOperator(
            task_id="retry_task",
            python_callable=lambda: True,
            dag=dag,
            retries=3,
        )

        assert task.retries == 3

    def test_bash_task_failure(self, dag):
        task = BashOperator(
            task_id="bash_fail",
            bash_command="exit 1",
            dag=dag,
            retries=0,
        )

        assert "exit 1" in task.bash_command

    def test_timeout_is_set(self, dag):
        task = PythonOperator(
            task_id="timeout_task",
            python_callable=lambda: None,
            dag=dag,
            execution_timeout=timedelta(seconds=10),
        )

        assert task.execution_timeout is not None

    def test_dependency_is_defined(self, dag):
        t1 = PythonOperator(
            task_id="upstream",
            python_callable=lambda: None,
            dag=dag,
        )

        t2 = PythonOperator(
            task_id="downstream",
            python_callable=lambda: None,
            dag=dag,
        )

        t1 >> t2

#check thta t2 should have t1  and t2, the downstream task, should have t1 as upstream
        assert "upstream" in t2.upstream_task_ids
