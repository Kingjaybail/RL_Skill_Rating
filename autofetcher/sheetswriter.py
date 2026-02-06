import gspread
import pandas as pd
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
CREDS_FILE = "autofetcher/rl-stats.json"
SPREADSHEET_ID = "1gh36UJ2sQv4_MOQ9DlleHgVua0hvqNCyQsoSFKoqcY4"
SHEET_NAME = "all_player_stats"

def write_player_row(player_name, averages):
    creds = Credentials.from_service_account_file(CREDS_FILE, scopes=SCOPES)
    client = gspread.authorize(creds)
    ws = client.open_by_key(SPREADSHEET_ID).worksheet(SHEET_NAME)

    row_dict = averages.to_dict()
    row_dict["player_name"] = player_name

    headers = ws.row_values(1)
    headers = [h.strip() for h in headers if h and h.strip()]

    if not headers:
        headers = ["player_name"] + [k for k in row_dict.keys() if k != "player_name"]
        ws.update("A1", [headers])
    else:
        if "player_name" in headers:
            headers.remove("player_name")
        headers = ["player_name"] + headers

        for k in row_dict.keys():
            if k != "player_name" and k not in headers:
                headers.append(k)

        ws.update("A1", [headers])

    col_a = ws.col_values(1)
    target_row = None
    for i, val in enumerate(col_a[1:], start=2):  
        if val == player_name:
            target_row = i
            break

    ordered_row = [row_dict.get(h, "") for h in headers]

    if target_row is not None:
        ws.update(f"A{target_row}", [ordered_row])
    else:
        ws.append_row(ordered_row, value_input_option="RAW")
