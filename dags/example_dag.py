"""
Example DAG for Airflow Local Lab
This is a simple workflow to demonstrate how Airflow works.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# Default settings for all tasks
default_args = {
    'owner': 'admin',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 25),
    'email_on_failure': True,
    'email_on_retry': False,
    'email': ['admin@example.com'],
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Create the DAG
dag = DAG(
    'example_workflow',
    default_args=default_args,
    description='A simple example workflow',
    schedule=None,  # Manual trigger only (not scheduled)
    catchup=False,
    tags=['example', 'tutorial'],
)


# Task 1: Print a welcome message
task_welcome = BashOperator(
    task_id='welcome_message',
    bash_command='echo "🚀 Welcome to Apache Airflow!"',
    dag=dag,
)


# Task 2: Python function to process data (simulated)
def process_data():
    """Simulate data processing"""
    import time
    print("📊 Starting data processing...")
    time.sleep(2)  # Simulate work
    print("✅ Data processing complete!")
    return "success"


task_process = PythonOperator(
    task_id='process_data',
    python_callable=process_data,
    dag=dag,
)


# Task 3: Python function to send notification (simulated)
def send_notification(**context):
    """Simulate sending a notification"""
    dag_run = context['dag_run']
    print(f"📧 Sending notification...")
    print(f"   DAG: {dag_run.dag_id}")
    print(f"   Run ID: {dag_run.run_id}")
    print(f"   Status: Success!")


task_notify = PythonOperator(
    task_id='send_notification',
    python_callable=send_notification,
    dag=dag,
)


# Task 4: Final cleanup
task_cleanup = BashOperator(
    task_id='cleanup',
    bash_command='echo "🧹 Cleanup completed. Workflow finished successfully!"',
    dag=dag,
)


# Define the workflow: Welcome → Process → Notify → Cleanup
task_welcome >> task_process >> task_notify >> task_cleanup
