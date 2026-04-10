import pandas as pd

def run_kpis():
    print("📊 ===== KPIs DEL DATASET =====")

    path = '/opt/airflow/data/processed/final_dataset.csv'
    df = pd.read_csv(path)

    print("📁 Dataset cargado correctamente")

    # =========================
    # KPI 1: total registros
    # =========================
    total_registros = len(df)
    print(f"✅ Total registros: {total_registros}")

    # =========================
    # KPI 2: canciones únicas
    # =========================
    total_canciones = df['track_id'].nunique()
    print(f"🎵 Total canciones únicas: {total_canciones}")

    # =========================
    # KPI 3: artistas únicos
    # =========================
    total_artistas = df['artist'].nunique()
    print(f"🎤 Total artistas únicos: {total_artistas}")

    # =========================
    # KPI 4: promedio popularidad
    # =========================
    promedio_pop = df['popularity'].mean()
    print(f"🔥 Popularidad promedio: {round(promedio_pop, 2)}")

    # =========================
    # KPI 5: top 5 artistas
    # =========================
    top_artistas = df['artist'].value_counts().head(5)
    print("🏆 Top 5 artistas:")
    print(top_artistas)

    print("✅ KPIs calculados correctamente")