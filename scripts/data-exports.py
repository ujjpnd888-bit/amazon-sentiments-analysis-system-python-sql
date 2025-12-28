# data_export.py
# Export results to CSV

from config import OUTPUT_CSV_PATH


def export_to_csv(df):
    df.to_csv(OUTPUT_CSV_PATH, index=False)
