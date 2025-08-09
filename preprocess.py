import pandas as pd

def preprocess_data(path):
    df = pd.read_csv(path, parse_dates=['date'])
    df['engagement'] = df['likes'] + df['comments'] + df['shares']
    df['engagement_rate'] = df['engagement'] / df['reach']
    return df
