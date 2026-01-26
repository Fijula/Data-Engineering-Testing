import os
import pytest
from airflow.models import DagBag

@pytest.mark.static
class TestDependencyGraph:
    """
    Static checks for DAG dependency structure
    """

    DAGS_FOLDER = os.path.join(os.path.dirname(__file__), "../../dags")

    def test_no_orphan_tasks(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)

        for dag in dag_bag.dags.values():
            if len(dag.tasks) <= 1:
                continue

            for task in dag.tasks:
                assert task.upstream_task_ids or task.downstream_task_ids, \
                    f"Orphan task {task.task_id} in {dag.dag_id}"

    def test_limited_root_tasks(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)
        MAX_ROOTS = 3

        for dag in dag_bag.dags.values():
            roots = [t for t in dag.tasks if not t.upstream_task_ids]
            assert len(roots) <= MAX_ROOTS

    def test_limited_leaf_tasks(self):
        dag_bag = DagBag(self.DAGS_FOLDER, include_examples=False)
        MAX_LEAFS = 3

        for dag in dag_bag.dags.values():
            leafs = [t for t in dag.tasks if not t.downstream_task_ids]
            assert len(leafs) <= MAX_LEAFS
