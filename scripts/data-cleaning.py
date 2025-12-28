# data_cleaning.py
# Clean and prepare text data

def clean_data(df):
    df = df.dropna()
    df["Opinion"] = df["Opinion"].astype(str)
    df["Opinion"] = df["Opinion"].str.strip()
    return df
