# Airflow MLOps Testing Framework 🧪

> **Complete test suite for Airflow as QA/SDET - Not UI testing, but infrastructure, data, and pipeline QA**

## 📋 Overview

This testing framework implements comprehensive quality assurance for Apache Airflow from an MLOps/DataOps perspective. It covers:

- ✅ **Static Analysis** - DAG validation, linting, dependency checking
- ✅ **Runtime Behavior** - Failure handling, retry mechanisms, SLA monitoring
- ✅ **Infrastructure Resilience** - Chaos engineering, component recovery, scaling
- ✅ **Data Quality** - Output validation, idempotency, duplicate detection

## 🏗️ Test Structure

```
tests/
├── static/                          # Static Analysis Tests
│   ├── test_dag_validation.py      # DAG import, structure validation
│   ├── test_dag_linting.py         # Code quality, best practices
│   └── test_dependency_graph.py    # Task dependency validation
│
├── runtime/                         # Runtime Behavior Tests
│   ├── test_failure_simulation.py  # Failure handling, error propagation
│   ├── test_retry_behavior.py      # Retry mechanisms, backoff strategies
│   └── test_sla_monitoring.py      # SLA compliance, performance testing
│
├── infrastructure/                  # Infrastructure Tests
│   ├── test_component_resilience.py # Chaos engineering (Redis, Worker, Scheduler)
│   └── test_scaling_load.py        # Load testing, scaling validation
│
├── data_quality/                    # Data Quality Tests
│   ├── test_output_validation.py   # Schema, completeness, correctness
│   ├── test_idempotency.py         # Idempotent execution, upsert behavior
│   └── test_duplicate_detection.py # Duplicate prevention and detection
│
├── conftest.py                      # Shared pytest fixtures
├── pytest.ini                       # Pytest configuration
├── requirements-test.txt            # Test dependencies
├── run_tests.sh                     # Test runner script
└── README.md                        # This file
```

## 🎯 Airflow Concepts → QA Testing Mapping

| Airflow Concept | QA Equivalent          | Test Category  |
| --------------- | ---------------------- | -------------- |
| DAG parsing     | Build validation       | Static         |
| Task retries    | Resilience testing     | Runtime        |
| Backfill        | Data recovery          | Runtime        |
| SLA             | Performance testing    | Runtime        |
| Alerts          | Monitoring             | Runtime        |
| Executor        | Infrastructure testing | Infrastructure |
| Scaling         | Load testing           | Infrastructure |
| Data output     | Data quality assurance | Data Quality   |

## 🚀 Getting Started

### Prerequisites

```bash
# Ensure you're in the tests directory
cd tests/

# Install test dependencies
pip install -r requirements-test.txt
```

### Quick Start

```bash
# Run all safe tests (excludes destructive chaos tests)
./run_tests.sh

# Run specific test suites
./run_tests.sh static          # Static analysis only
./run_tests.sh runtime         # Runtime behavior only
./run_tests.sh data_quality    # Data quality only
./run_tests.sh quick           # Fast tests only

# Run with coverage
./run_tests.sh coverage

# See all options
./run_tests.sh help
```

## 📊 Test Categories

### 1️⃣ Static Tests

**Purpose:** Validate DAG structure, code quality, and configuration before execution

**What they test:**

- ✅ DAG import without errors (build validation)
- ✅ Code linting and best practices
- ✅ Dependency graph correctness
- ✅ Configuration completeness
- ✅ Naming conventions
- ✅ Security (no hardcoded secrets)

**Run:**

```bash
pytest static/ -v
# or
./run_tests.sh static
```

**Example tests:**

- `test_no_import_errors()` - Ensures all DAGs can be imported
- `test_no_cycles_in_dags()` - Detects circular dependencies
- `test_dags_have_owners()` - Validates ownership is set
- `test_dag_retries_configured()` - Ensures retry policies exist

### 2️⃣ Runtime Tests

**Purpose:** Validate behavior during execution (failures, retries, performance)

**What they test:**

- ✅ Task failure handling
- ✅ Retry mechanisms and exponential backoff
- ✅ SLA compliance and alerting
- ✅ Timeout behavior
- ✅ Trigger rules
- ✅ Idempotent execution

**Run:**

```bash
pytest runtime/ -v
# or
./run_tests.sh runtime
```

**Example tests:**

- `test_task_failure_with_retry()` - Validates retry behavior
- `test_exponential_backoff()` - Ensures backoff strategy
- `test_sla_configuration_exists()` - Checks SLA definitions
- `test_timeout_failure()` - Validates execution timeouts

### 3️⃣ Infrastructure Tests

**Purpose:** Test system resilience and infrastructure behavior

**What they test:**

- ✅ Component recovery (Redis, Worker, Scheduler)
- ✅ Chaos engineering (kill services and recover)
- ✅ Service health checks
- ✅ Load testing and concurrent execution
- ✅ Scaling behavior
- ✅ Executor configuration

**⚠️ Warning:** These tests restart services. Only run in test environment!

**Run:**

```bash
# Infrastructure tests (with confirmation)
./run_tests.sh infrastructure

# Chaos tests only (destructive!)
./run_tests.sh chaos
```

**Example tests:**

- `test_kill_redis_recovery()` - Stops Redis, validates recovery
- `test_restart_scheduler()` - Restarts scheduler, checks continuity
- `test_concurrent_dag_triggers()` - Load testing with multiple DAG runs
- `test_worker_scaling()` - Validates horizontal scaling

### 4️⃣ Data Quality Tests

**Purpose:** Validate data correctness, completeness, and quality

**What they test:**

- ✅ Output schema validation
- ✅ Data completeness (no nulls in required fields)
- ✅ Data ranges and business rules
- ✅ Idempotency (same input → same output)
- ✅ Duplicate detection and prevention
- ✅ Referential integrity

**Run:**

```bash
pytest data_quality/ -v
# or
./run_tests.sh data_quality
```

**Example tests:**

- `test_output_schema_validation()` - Validates data structure
- `test_no_duplicate_primary_keys()` - Ensures uniqueness
- `test_multiple_runs_same_result()` - Validates idempotency
- `test_business_rule_validation()` - Checks business logic

## 🏃 Running Tests

### Run All Tests

```bash
./run_tests.sh all
```

### Run Specific Test File

```bash
pytest static/test_dag_validation.py -v
```

### Run Specific Test

```bash
pytest static/test_dag_validation.py::TestDAGValidation::test_no_import_errors -v
```

### Run Tests by Marker

```bash
# Run only fast tests
pytest -m "not slow" -v

# Run only chaos tests (destructive!)
pytest -m chaos -v

# Run load tests
pytest -m load -v
```

### Run with Coverage

```bash
pytest --cov=../dags --cov-report=html --cov-report=term-missing
# View report: open htmlcov/index.html
```

### Parallel Execution (faster)

```bash
pytest -n auto  # Uses all CPU cores
```

## 🎨 Test Markers

Tests are organized with pytest markers for easy filtering:

- `@pytest.mark.static` - Static analysis tests
- `@pytest.mark.runtime` - Runtime behavior tests
- `@pytest.mark.infrastructure` - Infrastructure tests
- `@pytest.mark.data_quality` - Data quality tests
- `@pytest.mark.chaos` - Destructive chaos engineering tests
- `@pytest.mark.load` - Load/performance tests
- `@pytest.mark.slow` - Tests that take longer to run
- `@pytest.mark.integration` - Require full Airflow environment

## 📝 Writing New Tests

### Static Test Example

```python
def test_dag_has_description(self):
    """Ensure all DAGs have documentation"""
    dag_bag = DagBag(dag_folder=self.DAGS_FOLDER, include_examples=False)

    for dag_id, dag in dag_bag.dags.items():
        assert dag.description, f"DAG {dag_id} has no description"
```

### Runtime Test Example

```python
def test_task_retry_delay(self):
    """Verify retry delay is configured"""
    task = PythonOperator(
        task_id='test_task',
        python_callable=lambda: None,
        retries=3,
        retry_delay=timedelta(minutes=5)
    )

    assert task.retry_delay >= timedelta(minutes=1)
```

### Data Quality Test Example

```python
def test_no_nulls_in_output(self, output_data):
    """Validate no null values in critical fields"""
    critical_fields = ['id', 'timestamp', 'value']

    for field in critical_fields:
        assert output_data[field].notna().all()
```

## 🔧 Configuration

### pytest.ini

Configure test discovery, markers, logging, and output formatting.

### conftest.py

Shared fixtures available to all tests:

- `airflow_home` - Airflow installation directory
- `dags_folder` - Location of DAG files
- `docker_compose_available` - Check if Docker is available
- `test_data_folder` - Test data directory

## 📈 CI/CD Integration

### GitHub Actions Example

```yaml
name: Airflow Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.10"

      - name: Install dependencies
        run: |
          pip install -r tests/requirements-test.txt

      - name: Run static tests
        run: pytest tests/static/ -v

      - name: Run runtime tests
        run: pytest tests/runtime/ -v

      - name: Run data quality tests
        run: pytest tests/data_quality/ -v
```

## 🎯 Test Execution Strategy

### For Development

```bash
# Quick feedback - fast tests only
./run_tests.sh quick
```

### For Pull Requests

```bash
# All non-destructive tests
./run_tests.sh all
```

### For Pre-Deployment

```bash
# Full test suite including infrastructure
./run_tests.sh static
./run_tests.sh runtime
./run_tests.sh data_quality
./run_tests.sh infrastructure
```

### For Production Monitoring

```bash
# Regular health checks
pytest infrastructure/test_component_resilience.py::TestComponentResilience::test_all_services_running
```

## 📊 Understanding Test Results

### Success ✅

```
tests/static/test_dag_validation.py::TestDAGValidation::test_no_import_errors PASSED
```

### Failure ❌

```
tests/static/test_dag_validation.py::TestDAGValidation::test_no_import_errors FAILED
AssertionError: DAG import failures detected: {'my_dag': "No module named 'missing_module'"}
```

### Skipped ⏭️

```
tests/infrastructure/test_component_resilience.py::TestComponentResilience::test_kill_redis_recovery SKIPPED
Reason: Docker Compose not available
```

## 🛠️ Troubleshooting

### Tests fail with "Docker not available"

```bash
# Ensure Docker is running
docker --version
docker compose version

# Check if services are up
docker compose ps
```

### DAG import errors

```bash
# Test DAG imports manually
docker compose exec airflow-webserver airflow dags list

# Check for syntax errors
python -m py_compile dags/my_dag.py
```

### Test dependencies missing

```bash
# Reinstall test dependencies
pip install -r tests/requirements-test.txt --upgrade
```

## 💡 Best Practices

1. **Run static tests frequently** - Catch issues early in development
2. **Run full suite before merging** - Ensure no regressions
3. **Use markers to filter tests** - Run relevant tests for your changes
4. **Keep tests fast** - Mark slow tests appropriately
5. **Test data quality** - Validate outputs, not just execution
6. **Document test intent** - Clear docstrings explaining what and why
7. **Isolate chaos tests** - Only run destructive tests in test environments

## 📚 Additional Resources

- [Airflow Testing Documentation](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html#testing-dags)
- [Pytest Documentation](https://docs.pytest.org/)
- [Data Quality Testing Guide](https://www.dataengineeringpodcast.com/great-expectations-data-quality-episode-113/)

## 🤝 Contributing

When adding new tests:

1. Place in appropriate directory (static/runtime/infrastructure/data_quality)
2. Add appropriate pytest markers
3. Include clear docstrings explaining QA concept
4. Update this README if adding new test categories

## 📞 Support

For issues or questions:

- Check existing tests for examples
- Review pytest output for detailed error messages
- Ensure Docker services are healthy: `docker compose ps`

---

**Remember:** This is infrastructure + data + pipeline QA, not UI testing! 🎯
