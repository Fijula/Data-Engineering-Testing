import os
import pytest
from airflow.models import DagBag
from airflow.utils.dag_cycle_tester import check_cycle

@pytest.mark.static
class TestDAGValidation:
    """
    Static checks for DAG correctness and structure
    """

    DAGS_FOLDER = os.path.join(os.path.dirname(__file__), "../../dags")

    def test_dags_import_without_errors(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)
        assert not dag_bag.import_errors, dag_bag.import_errors

    def test_dags_have_owner_and_tags(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)

        for dag in dag_bag.dags.values():
            assert dag.owner
            assert dag.tags

    def test_dags_have_schedule(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)

        for dag in dag_bag.dags.values():
            assert dag.schedule or hasattr(dag, "schedule_interval")

    def test_no_cycles_in_dags(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)

        for dag in dag_bag.dags.values():
            check_cycle(dag)

    def test_reasonable_task_count(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)
        MAX_TASKS = 50

        for dag in dag_bag.dags.values():
            assert len(dag.tasks) <= MAX_TASKS
