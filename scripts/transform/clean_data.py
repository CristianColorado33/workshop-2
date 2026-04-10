import pandas as pd

def clean_spotify(df):
    df = df.drop_duplicates()

    # renombrar columnas para estandarizar
    df = df.rename(columns={
        "artists": "artist",
        "track_name": "track_name"
    })

    # eliminar nulos importantes
    df = df.dropna(subset=["artist", "track_name"])

    # normalizar texto
    df["artist"] = df["artist"].str.strip().str.lower()
    df["track_name"] = df["track_name"].str.strip().str.lower()

    print("✅ Spotify cleaned")
    return df


def clean_grammys(df):
    df = df.drop_duplicates()

    df = df.dropna(subset=["artist", "nominee"])

    df["artist"] = df["artist"].str.strip().str.lower()
    df["nominee"] = df["nominee"].str.strip().str.lower()

    print("✅ Grammys cleaned")
    return df