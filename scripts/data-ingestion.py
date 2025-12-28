# data_ingestion.py
# Fetch data from Google Sheets

import pandas as pd
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config import SCOPES, SPREADSHEET_ID, DATA_RANGE


def fetch_data():
    flow = InstalledAppFlow.from_client_secrets_file(
        "../credentials.json", SCOPES
    )
    creds = flow.run_local_server(port=0)

    service = build("sheets", "v4", credentials=creds)
    sheet = service.spreadsheets().values()

    result = sheet.get(
        spreadsheetId=SPREADSHEET_ID,
        range=DATA_RANGE
    ).execute()

    values = result.get("values", [])
    df = pd.DataFrame(values[1:], columns=values[0])
    return df
