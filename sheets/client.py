"""
Google Sheets を操作する専用クラス
"""
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from config import SPREADSHEET_ID


class SheetClient:
    """
    Google Sheets を操作する専用クラス
    """

    def __init__(self):
        # Google API の権限スコープ
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive",
        ]

        # サービスアカウントで認証
        creds = ServiceAccountCredentials.from_json_keyfile_name(
            "service_account.json", scope
        )

        client = gspread.authorize(creds)

        # log3 シートを取得
        self.sheet = client.open_by_key(SPREADSHEET_ID).worksheet("log1")

        print([s.title for s in client.openall()])


    def append(self, row: list):
        """
        1行追加する
        """
        self.sheet.append_row(row, value_input_option="RAW")

    def delete_last_row(self):
        """
        最終行を削除（ヘッダは残す）
        """
        rows = len(self.sheet.get_all_values())
        if rows > 1:
            self.sheet.delete_rows(rows)
