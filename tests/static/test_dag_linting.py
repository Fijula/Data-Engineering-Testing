import os
import pytest
from airflow.models import DagBag

@pytest.mark.static
class TestDAGLinting:
    """
    Static checks for DAG code quality and safety
    """

    DAGS_FOLDER = os.path.join(os.path.dirname(__file__), "../../dags")

    def test_unique_dag_ids(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)
        dag_ids = list(dag_bag.dags.keys())

        assert len(dag_ids) == len(set(dag_ids)), "Duplicate DAG IDs found"

    def test_unique_task_ids_per_dag(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)

        for dag in dag_bag.dags.values():
            task_ids = [t.task_id for t in dag.tasks]
            assert len(task_ids) == len(set(task_ids)), \
                f"Duplicate task IDs in DAG {dag.dag_id}"

    def test_no_hardcoded_secrets(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)
        forbidden = ["password=", "api_key=", "secret=", "token="]

        for dag in dag_bag.dags.values():
            with open(dag.fileloc) as f:
                content = f.read().lower()
                for key in forbidden:
                    assert key not in content, \
                        f"Hardcoded secret found in {dag.dag_id}"

    def test_dag_naming_convention(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)

        for dag_id in dag_bag.dags:
            assert dag_id.islower()
            assert not dag_id.startswith("_")
