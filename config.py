"""
アプリ全体で使用する設定値を管理するファイル
"""
import os
from dotenv import load_dotenv

# .env ファイルを読み込む
load_dotenv()

# Slack Bot Token（xoxb- で始まる）
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")

# Socket Mode 用 App Token（xapp- で始まる）
SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN")

# Google Spreadsheet ID
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")

# ログ投稿用 Slack チャンネル ID
LOG_POST_CHANNEL_ID = os.getenv("LOG_POST_CHANNEL_ID")

# /logを使用できるSlack チャンネルID
ALLOWED_CHANNEL_ID = os.getenv("ALLOWED_CHANNEL_ID")

# スプレッドシートの列構成
# 列を増やしても他のコードを壊さないための定義
COLUMN_SCHEMA = [
    "timestamp",
    "username",
    "type",
    "content",
]
