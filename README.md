# Apache Airflow Local Lab

Local development environment for Apache Airflow using Docker Compose with CeleryExecutor.

## Overview

This project provides a containerized Airflow setup suitable for local development and testing of data pipelines. It includes PostgreSQL for metadata storage, Redis as a message broker, and the Airflow webserver and scheduler components.

## Architecture

The setup consists of four services:

- **PostgreSQL**: Metadata database for Airflow
- **Redis**: Message broker for Celery executor
- **Airflow Webserver**: Web UI accessible at `http://localhost:8080`
- **Airflow Scheduler**: Orchestrates task execution

## Project Structure

```
airflow-local-lab/
├── docker-compose.yaml    # Service definitions
├── dags/                  # DAG definitions
├── logs/                  # Airflow logs
├── plugins/               # Custom plugins
└── config/                # Additional configuration
```

---

## 🚀 Step-by-Step Guide to Run Airflow

### Prerequisites:

- ✅ Docker Desktop installed and running
- ✅ Terminal/Command Line access

### Fresh Start (First Time Setup):

#### Step 1: Navigate to Project Directory

```bash
cd "/Users/fijula/MLOPS_AILOPS_LLMOPS/ airflow-local-lab"
```

#### Step 2: Create Required Folders (Already Done ✅)

```bash
mkdir -p dags logs plugins config
```

#### Step 3: Start Database Containers

```bash
docker compose up -d postgres redis
```

## Creating DAGs

Place your DAG files in the `dags/` directory. Airflow scans this folder every 30 seconds.

Example DAG:

```python
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 25),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'example_dag',
    default_args=default_args,
    description='Example DAG',
    schedule_interval=timedelta(days=1),
    catchup=False,
)

task1 = BashOperator(
    task_id='task_1',
    bash_command='echo "Task 1"',
    dag=dag,
)

task2 = BashOperator(
    task_id='task_2',
    bash_command='echo "Task 2"',
    dag=dag,
)

task1 >> task2
```

---

## 🛠️ Troubleshooting

### Issue 1: "localhost:8080 not working"

**Solution:**

```bash
# Check if services are running
docker compose ps

# If stopped, start them
docker compose up -d

# Wait 30 seconds and try again
```

### Issue 2: "Database not initialized" error

**Solution:**

```bash
docker compose run airflow-webserver airflow db init
docker compose up -d
```

### Issue 3: Can't login to web UI

**Solution:**

````bash
# Reset admin password
docker compose run airflow-webserver airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
## Troubleshooting

### Web UI not accessible
```bash
docker compose ps
docker compose logs airflow-webserver
````

### Database initialization error

```bash
docker compose run airflow-webserver airflow db init
docker compose restart
```

### DAG not appearing

- Check file syntax
- View scheduler logs: `docker compose logs airflow-scheduler`
- Wait 30-60 seconds for scan cycle

### Reset environment

```bash
docker compose down -v
# Re-run initial setup steps
```

## Useful Commands

```bash
# List DAGs
docker compose run airflow-webserver airflow dags list

# Test a task
docker compose run airflow-webserver airflow tasks test <dag_id> <task_id> <date>

# Access Airflow CLI
docker compose run airflow-webserver airflow <command>
```

## Configuration

Key environment variables in docker-compose.yaml:

- `AIRFLOW__CORE__EXECUTOR: CeleryExecutor`
- `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN`: PostgreSQL connection string
- `AIRFLOW__CELERY__BROKER_URL`: Redis connection string
- `AIRFLOW__CORE__LOAD_EXAMPLES`: Set to "true" to load example DAGs

## References

- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [Airflow Docker Guide](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html)
