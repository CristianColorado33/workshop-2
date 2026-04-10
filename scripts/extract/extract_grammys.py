import pandas as pd

def extract_grammys(path):
    df = pd.read_csv(path)
    print("✅ Grammys data loaded")
    print(df.head())
    return df