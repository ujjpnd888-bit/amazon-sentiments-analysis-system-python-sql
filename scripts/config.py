# config.py
# Central configuration file

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

SPREADSHEET_ID = "1gx9gzPF4vCGdgzqUYHMegr9oHjD6vASOnM4tLmmwKLo"
DATA_RANGE = "Form Responses 1!A:F"

OUTPUT_CSV_PATH = "../output/sentiment_output.csv"

POSITIVE_THRESHOLD = 0.5
NEGATIVE_THRESHOLD = -0.5
