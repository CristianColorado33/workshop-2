from extract.extract_spotify import extract_spotify
from extract.extract_grammys import extract_grammys
from transform.clean_data import clean_spotify, clean_grammys
from transform.merge_data import merge_datasets

spotify_path = "/opt/airflow/data/raw/spotify_dataset.csv"

spotify_df = extract_spotify(spotify_path)
grammys_df = extract_grammys()

spotify_clean = clean_spotify(spotify_df)
grammys_clean = clean_grammys(grammys_df)

merged = merge_datasets(spotify_clean, grammys_clean)

print("🚀 ETL Transform completo")