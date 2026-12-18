
from datetime import datetime

from airflow import DAG
from airflow import PythonOperator

from backend.extractors.mock_data_generator import (
    generate_events
)

from backend.extractors.github_extractor import extract_github
from backend.extractors.slack_extractor import extract_slack
from backend.extractors.jira_extractor import extract_jira
from backend.extractors.vscode_extractor import extract_vscode


with DAG(
    dag_id="cognistream_pipeline",
    start_date=datetime(2026, 12, 14),
    schedule="@daily",
    catchup=False,
    tags=["cognistream", "analytics"]
) as dag:

    generate = PythonOperator(
        task_id="generate_mock_events",
        python_callable=generate_events
    )

    github = PythonOperator(
        task_id="extract_github",
        python_callable=extract_github
    )

    slack = PythonOperator(
        task_id="extract_slack",
        python_callable=extract_slack
    )

    jira = PythonOperator(
        task_id="extract_jira",
        python_callable=extract_jira
    )

    vscode = PythonOperator(
        task_id="extract_vscode",
        python_callable=extract_vscode
    )

    generate >> [github, slack, jira, vscode]
