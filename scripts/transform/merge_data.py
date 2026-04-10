import pandas as pd

def merge_datasets(spotify_df, grammys_df):
    merged = pd.merge(
        spotify_df,
        grammys_df,
        left_on="artist",
        right_on="artist",
        how="left"
    )

    print("✅ Datasets merged")
    print(merged.head())

    return merged