import pandas as pd

def extract_data(path):
    df = pd.read_csv(path)
    print("Extraction complete!")
    print(df.head())
    return df