# Apache Airflow Local Lab - Complete Guide

## 📋 Table of Contents

1. [What is This Project?](#what-is-this-project)
2. [Project Structure](#project-structure)
3. [What I Did to Fix the Issue](#what-i-did-to-fix-the-issue)
4. [Understanding Each Component](#understanding-each-component)
5. [Step-by-Step Guide to Run Airflow](#step-by-step-guide-to-run-airflow)
6. [How to Use Airflow](#how-to-use-airflow)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 What is This Project?

This is a **local Apache Airflow environment** running in Docker containers.

**What is Apache Airflow?**

- Airflow is a tool for **scheduling and monitoring workflows**
- Think of it as a smart task manager that can:
  - Run tasks automatically at specific times (like cron jobs)
  - Run tasks in a specific order (Task A → Task B → Task C)
  - Retry tasks if they fail
  - Monitor and visualize your workflows

**Real-world example:**
Imagine you need to:

1. Download data from an API every morning at 6 AM
2. Clean the data
3. Store it in a database
4. Send a report email

Airflow can automate all of this!

---

## 📁 Project Structure

```
airflow-local-lab/
│
├── docker-compose.yaml    # Defines all the services (containers)
├── dags/                  # Your workflow definitions go here
├── logs/                  # Airflow logs (auto-generated)
├── plugins/               # Custom Airflow plugins (advanced)
├── config/                # Configuration files
└── README.md             # This file
```

### What Each Folder Does:

| Folder/File             | Purpose                                                     | You'll Use This For                                   |
| ----------------------- | ----------------------------------------------------------- | ----------------------------------------------------- |
| **docker-compose.yaml** | Configuration file that tells Docker what containers to run | Rarely edit (only for config changes)                 |
| **dags/**               | Store your workflow files here                              | **MAIN FOLDER** - Put your Python workflow files here |
| **logs/**               | Auto-generated logs from Airflow                            | Debugging when things go wrong                        |
| **plugins/**            | Custom code to extend Airflow                               | Advanced use cases                                    |
| **config/**             | Extra configuration                                         | Optional settings                                     |

---

## 🔧 What I Did to Fix the Issue

### The Problem:

When you first ran `docker compose up`, the containers started but **crashed immediately** with this error:

```
ERROR: You need to initialize the database. Please run `airflow db init`
```

### Why It Happened:

- Airflow needs a **database** to store information about workflows, tasks, users, etc.
- The database (PostgreSQL) was running, but it was **empty** - no tables existed
- The webserver and scheduler couldn't start without the database structure

### The Solution (3 Steps):

#### Step 1: Initialize the Database ✅

```bash
docker compose run airflow-webserver airflow db init
```

**What this did:**

- Created all the necessary database tables in PostgreSQL
- Set up the Airflow schema (structure)
- Prepared the database for Airflow to use

#### Step 2: Create Admin User ✅

```bash
docker compose run airflow-webserver airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin
```

**What this did:**

- Created a user account so you can log into the web UI
- Username: `admin`
- Password: `admin`

#### Step 3: Restart Services ✅

```bash
docker compose up -d
```

**What this did:**

- Started all services in the background (`-d` = detached mode)
- Now the webserver and scheduler could start successfully because the database was ready

---

## 🏗️ Understanding Each Component

Your Airflow setup has **4 containers** (services):

### 1. **PostgreSQL** (Database) 🗄️

```yaml
postgres:
  image: postgres:13
  environment:
    POSTGRES_USER: airflow
    POSTGRES_PASSWORD: airflow
    POSTGRES_DB: airflow
```

**What it does:**

- Stores all Airflow data: workflows, task history, user accounts, connections
- Like a filing cabinet for Airflow

**Port:** Internal (not exposed to your computer)

---

### 2. **Redis** (Message Queue) 📬

```yaml
redis:
  image: redis:latest
```

**What it does:**

- Acts as a "message broker"
- When the scheduler wants a task to run, it sends a message through Redis
- Think of it as a post office delivering messages between Airflow components

**Port:** Internal (not exposed to your computer)

---

### 3. **Airflow Webserver** (Web UI) 🌐

```yaml
airflow-webserver:
  image: apache/airflow:2.7.3
  ports:
    - "8080:8080"
  command: webserver
```

**What it does:**

- Provides the web interface (UI) you access in your browser
- Shows your workflows, task status, logs, etc.
- Where you interact with Airflow visually

**Port:** `http://localhost:8080`

**Key Environment Variables:**

- `AIRFLOW__CORE__EXECUTOR: CeleryExecutor` - Uses Celery for distributed task execution
- `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN` - Connects to PostgreSQL database
- `AIRFLOW__CELERY__BROKER_URL` - Connects to Redis message broker
- `AIRFLOW__CORE__LOAD_EXAMPLES: "false"` - Don't load example DAGs

---

### 4. **Airflow Scheduler** (Task Manager) ⏰

```yaml
airflow-scheduler:
  image: apache/airflow:2.7.3
  command: scheduler
```

**What it does:**

- The "brain" of Airflow
- Monitors all workflows and decides when tasks should run
- Sends tasks to Redis to be executed
- Checks schedules and dependencies

**Port:** No web interface (runs in background)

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

Wait 10 seconds for them to be ready.

#### Step 4: Initialize Airflow Database (One Time Only)

```bash
docker compose run airflow-webserver airflow db init
```

This takes ~1 minute.

#### Step 5: Create Admin User (One Time Only)

```bash
docker compose run airflow-webserver airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin
```

#### Step 6: Start All Services

```bash
docker compose up -d
```

#### Step 7: Access Airflow Web UI

1. Open your browser
2. Go to: `http://localhost:8080`
3. Login with:
   - **Username:** `admin`
   - **Password:** `admin`

---

### Daily Usage (After Initial Setup):

#### Start Airflow:

```bash
cd "/Users/fijula/MLOPS_AILOPS_LLMOPS/ airflow-local-lab"
docker compose up -d
```

#### Stop Airflow:

```bash
docker compose down
```

#### View Logs:

```bash
# All services
docker compose logs

# Specific service
docker compose logs airflow-webserver
docker compose logs airflow-scheduler

# Follow logs in real-time
docker compose logs -f airflow-scheduler
```

#### Check Service Status:

```bash
docker compose ps
```

#### Restart Services:

```bash
docker compose restart
```

#### Stop and Remove Everything (Clean Slate):

```bash
docker compose down -v  # -v removes volumes (database data)
```

⚠️ Warning: This deletes all data!

---

## 📝 How to Use Airflow

### Creating Your First Workflow (DAG)

A **DAG** (Directed Acyclic Graph) is a workflow definition in Airflow.

#### Step 1: Create a Python File in `dags/` Folder

Create a file: `dags/my_first_dag.py`

```python
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# Define default arguments for all tasks
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 25),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
dag = DAG(
    'my_first_dag',                    # DAG name (must be unique)
    default_args=default_args,
    description='A simple tutorial DAG',
    schedule_interval=timedelta(days=1),  # Run daily
    catchup=False,                     # Don't run for past dates
)

# Task 1: Print hello using bash
task1 = BashOperator(
    task_id='print_hello',
    bash_command='echo "Hello from Airflow!"',
    dag=dag,
)

# Task 2: Run Python function
def print_date():
    print(f"Current date is: {datetime.now()}")

task2 = PythonOperator(
    task_id='print_date',
    python_callable=print_date,
    dag=dag,
)

# Task 3: Another bash task
task3 = BashOperator(
    task_id='print_goodbye',
    bash_command='echo "Goodbye!"',
    dag=dag,
)

# Define task dependencies (order of execution)
task1 >> task2 >> task3  # task1 runs first, then task2, then task3
```

#### Step 2: Wait for Airflow to Detect the DAG

- Airflow scans the `dags/` folder every 30 seconds
- Refresh the web UI after ~30 seconds
- Your DAG should appear in the list

#### Step 3: Enable and Trigger the DAG

1. In the web UI, find your DAG
2. Toggle the switch to **ON** (enable)
3. Click the ▶️ (play) button to manually trigger it
4. Watch the tasks execute in real-time!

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

```bash
# Reset admin password
docker compose run airflow-webserver airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin
```

### Issue 4: DAG not showing up

**Solutions:**

- Check the file is in the `dags/` folder
- Check for Python syntax errors
- View scheduler logs: `docker compose logs airflow-scheduler`
- Wait 30-60 seconds for Airflow to scan

### Issue 5: Container keeps restarting

**Solution:**

```bash
# View logs to see the error
docker compose logs airflow-webserver
docker compose logs airflow-scheduler

# Often fixed by reinitializing
docker compose down -v
# Then follow "Fresh Start" steps above
```

---

## 📚 Key Concepts Summary

| Term          | Meaning                                           |
| ------------- | ------------------------------------------------- |
| **DAG**       | Your workflow definition (a Python file)          |
| **Task**      | A single step in your workflow                    |
| **Operator**  | Type of task (BashOperator, PythonOperator, etc.) |
| **Scheduler** | Decides when to run tasks                         |
| **Executor**  | Runs the tasks                                    |
| **Webserver** | The UI you see in the browser                     |

---

## 🎓 Next Steps

1. **Read the official Airflow tutorial:** https://airflow.apache.org/docs/apache-airflow/stable/tutorial.html
2. **Explore example DAGs:** Set `AIRFLOW__CORE__LOAD_EXAMPLES: "true"` in docker-compose.yaml
3. **Learn about different operators:** https://airflow.apache.org/docs/apache-airflow/stable/_api/airflow/operators/index.html
4. **Build a real workflow:** Start with a simple data pipeline

---

## 🔗 Useful Commands Cheat Sheet

```bash
# Start Airflow
docker compose up -d

# Stop Airflow
docker compose down

# View all logs
docker compose logs

# View specific service logs
docker compose logs airflow-webserver -f

# Check service status
docker compose ps

# Access Airflow CLI
docker compose run airflow-webserver airflow <command>

# List all DAGs
docker compose run airflow-webserver airflow dags list

# Test a specific task
docker compose run airflow-webserver airflow tasks test <dag_id> <task_id> <date>

# Restart all services
docker compose restart
```

---

## ✅ Your Current Status

✅ Database initialized  
✅ Admin user created (username: `admin`, password: `admin`)  
✅ All services running  
✅ Web UI accessible at `http://localhost:8080`

**You're ready to start creating workflows!** 🎉

---

## 📧 Need Help?

- **Airflow Documentation:** https://airflow.apache.org/docs/
- **Community Slack:** https://apache-airflow-slack.herokuapp.com/
- **Stack Overflow:** Search "apache-airflow" tag
