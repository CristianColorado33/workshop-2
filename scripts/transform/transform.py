import pandas as pd

def transform_data(spotify_df, grammys_df):

    # ======================
    # LIMPIEZA
    # ======================
    spotify_df = spotify_df.dropna()
    grammys_df = grammys_df.dropna()

    # ======================
    # DIM ARTIST
    # ======================
    dim_artist = spotify_df[['artists']].drop_duplicates().reset_index(drop=True)
    dim_artist['artist_id'] = dim_artist.index

    # ======================
    # DIM TRACK
    # ======================
    dim_track = spotify_df[['track_id', 'track_name']].drop_duplicates().reset_index(drop=True)

    # ======================
    # DIM YEAR
    # ======================
    dim_year = grammys_df[['year']].drop_duplicates().reset_index(drop=True)

    # ======================
    # FACT TABLE
    # ======================
    fact_music = spotify_df.merge(dim_artist, on='artists', how='left')

    fact_music = fact_music[['track_id', 'artist_id', 'popularity', 'danceability', 'energy']]

    # ======================
    # EXPORTAR CSV
    # ======================
    dim_artist.to_csv('/opt/airflow/data/processed/dim_artist.csv', index=False)
    dim_track.to_csv('/opt/airflow/data/processed/dim_track.csv', index=False)
    dim_year.to_csv('/opt/airflow/data/processed/dim_year.csv', index=False)
    fact_music.to_csv('/opt/airflow/data/processed/fact_music.csv', index=False)

    print("✅ Transformación completa con modelo dimensional")