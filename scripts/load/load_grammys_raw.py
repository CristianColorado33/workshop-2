import pandas as pd
from sqlalchemy import create_engine

# conexión a postgres (contenedor)
engine = create_engine(
    "postgresql+psycopg2://airflow:airflow@postgres:5432/etl_db"
)

# ruta dentro del contenedor airflow
file_path = "/opt/airflow/data/raw/the_grammy_awards.csv"

try:
    df = pd.read_csv(file_path)

    print("✅ CSV leído correctamente")
    print(df.head())

    # cargar a tabla raw
    df.to_sql("grammy_awards_raw", engine, if_exists="replace", index=False)

    print("✅ Datos cargados a grammy_awards_raw")

except Exception as e:
    print(f"❌ Error: {e}")