import sys
import os

# 🔥 IMPORTANTE: agregar el path del proyecto
sys.path.append('/opt/airflow')

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

# IMPORTS
from scripts.extract.extract_spotify import extract_spotify
from scripts.extract.extract_grammys import extract_grammys
from scripts.transform.run_transform import run_transform
from scripts.load.load_to_csv import load_to_csv
from scripts.load.load_to_dw import load_to_dw
from scripts.kpis.kpis import run_kpis

# PATHS
SPOTIFY_PATH = '/opt/airflow/data/raw/spotify_dataset.csv'
GRAMMYS_PATH = '/opt/airflow/data/raw/the_grammy_awards.csv'

# DAG
with DAG(
    dag_id='etl_music_pipeline',
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,
    catchup=False
) as dag:

    # ======================
    # TASK EXTRACT
    # ======================
    def task_extract(**kwargs):
        spotify_df = extract_spotify(SPOTIFY_PATH)
        grammys_df = extract_grammys(GRAMMYS_PATH)

        # Guardar en XCOM (formato JSON)
        kwargs['ti'].xcom_push(key='spotify', value=spotify_df.to_json())
        kwargs['ti'].xcom_push(key='grammys', value=grammys_df.to_json())

    # ======================
    # TASK TRANSFORM
    # ======================
    def task_transform(**kwargs):
        import pandas as pd

        spotify_json = kwargs['ti'].xcom_pull(key='spotify')
        grammys_json = kwargs['ti'].xcom_pull(key='grammys')

        spotify_df = pd.read_json(spotify_json)
        grammys_df = pd.read_json(grammys_json)

        # 🔥 ejecuta todo el ETL de transformación
        run_transform(spotify_df, grammys_df)

    # ======================
    # TASK LOAD CSV
    # ======================
    def task_load_csv():
        load_to_csv()

    # ======================
    # TASK LOAD DW
    # ======================
    def task_load_dw():
        load_to_dw()

    def task_kpis():
        run_kpis()

    # ======================
    # OPERATORS
    # ======================
    extract = PythonOperator(
        task_id='extract',
        python_callable=task_extract
    )

    transform = PythonOperator(
        task_id='transform',
        python_callable=task_transform
    )

    load_csv = PythonOperator(
        task_id='load_csv',
        python_callable=task_load_csv
    )

    load_dw = PythonOperator(
        task_id='load_dw',
        python_callable=task_load_dw
    )

    kpis = PythonOperator(
    task_id='kpis',
    python_callable=task_kpis
    )


    # ======================
    # DEPENDENCIAS
    # ======================
    extract >> transform >> load_csv >> load_dw >> kpis 