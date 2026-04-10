import pandas as pd

def extract_spotify(path):
    df = pd.read_csv(path)
    print("✅ Spotify data loaded")
    print(df.head())
    return df