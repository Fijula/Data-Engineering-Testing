import pytest
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator


@pytest.mark.runtime
class TestSLAMonitoring:
    """
    Simple runtime checks for SLA configuration in Airflow
    """

    def test_dag_has_sla_configured(self):
        dag = DAG(
            dag_id="example_sla_dag",
            default_args={
                "owner": "data_team",
                "start_date": datetime(2024, 1, 1),
                "sla": timedelta(hours=2),
            },
            schedule="@daily",
        )

        assert dag.default_args.get("sla") is not None


    def test_sla_is_reasonable(self):
        dag = DAG(
        dag_id="example",
        default_args={
            "start_date": datetime(2024, 1, 1),
            "sla": timedelta(hours=2),
        },
        schedule="@daily",
    )

        sla = dag.default_args.get("sla")

        assert sla is not None
        assert sla >= timedelta(minutes=1)
        assert sla <= timedelta(hours=4)
    def test_sla_miss_callback_exists(self):
        def sla_miss_callback(*args, **kwargs):
            pass  # real life → send Slack / email alert

        dag = DAG(
            dag_id="sla_callback_dag",
            default_args={
                "owner": "data_team",
                "start_date": datetime(2024, 1, 1),
            },
            sla_miss_callback=sla_miss_callback,
            schedule="@daily",
        )

        assert dag.sla_miss_callback is not None

 #if any dag runs longer than a threshold, alert
    def test_task_timeout_configured(self):
        dag = DAG(
            dag_id="timeout_dag",
            default_args={"start_date": datetime(2026, 1, 1)},
            schedule=None,
        )

        task = PythonOperator(
            task_id="long_task",
            python_callable=lambda: None,
            dag=dag,
            execution_timeout=timedelta(minutes=10),
        )

        assert task.execution_timeout is not None
        assert task.execution_timeout <= timedelta(hours=1)
