import pandas as pd
from sqlalchemy import create_engine

def load_to_dw():

    engine = create_engine("postgresql+psycopg2://airflow:airflow@postgres/etl_db")

    dim_artist = pd.read_csv('/opt/airflow/data/processed/dim_artist.csv')
    dim_track = pd.read_csv('/opt/airflow/data/processed/dim_track.csv')
    dim_year = pd.read_csv('/opt/airflow/data/processed/dim_year.csv')
    fact_music = pd.read_csv('/opt/airflow/data/processed/fact_music.csv')

    dim_artist.to_sql('dim_artist', engine, if_exists='replace', index=False)
    dim_track.to_sql('dim_track', engine, if_exists='replace', index=False)
    dim_year.to_sql('dim_year', engine, if_exists='replace', index=False)
    fact_music.to_sql('fact_music', engine, if_exists='replace', index=False)

    print("✅ Datos cargados al Data Warehouse")