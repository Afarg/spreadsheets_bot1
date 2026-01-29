# slack-spreadsheets-test1
## Slack × Google Spreadsheets Bot
Slack上のメッセージを取得し、
ログとして Google スプレッドシートに記録＆Slackに通知 するBotです。

## 概要

このBotは以下の処理を行います。

Slackのイベント（メッセージ等）を受信

メッセージ内容をログ用データに整形

Google スプレッドシートへ記録

指定したSlackチャンネルへ通知（UI/UXを考慮した表示）

主な機能

Slack Bot (Bolt for Python / Async)

Google Spreadsheet 連携（Service Account）

ログの自動記録

Slack Block Kit を使った見やすい通知

## 主な機能

Slack Bot (Bolt for Python / Async)

Google Spreadsheet 連携（Service Account）

ログの自動記録

Slack Block Kit を使った見やすい通知

project/
├── app.py                 # アプリのエントリーポイント
├── config.py              # 設定値の読み込み
├── .env                   # 環境変数（※Git管理しない）
├── service_account.json   # Google認証情報（※Git管理しない）
│
├── core/
│   ├── notifier.py        # Slack通知処理
│   ├── record.py          # ログデータ作成処理
│   ├── queue.py           # 非同期キュー処理
│   └── ui.py              # UI用Block定義
│
├── sheets/
│   └── client.py          # Google Sheets操作
│
└── README.md


## 使用技術

Python 3.10 以上

Slack Bolt for Python

Google Sheets API

asyncio

pytz

## 事前準備
1. Python 仮想環境の作成

python -m venv venv
# Windows
venv\Scripts\activate
# Mac / Linux
source venv/bin/activate

## 2. 必要ライブラリのインストール
pip install slack-bolt gspread oauth2client pytz python-dotenv

## 3. Slack Bot の作成

Slack API ページで App を作成

Bot Token を取得

Event Subscriptions を有効化

必要なスコープを追加

chat:write

channels:history

app_mentions:read

## 4. Google Spreadsheet の準備

Google Cloud で Service Account を作成

service_account.json を取得

スプレッドシートを作成

Service Account のメールアドレスを共有に追加（編集権限）

### 環境変数設定（.env）

.env ファイルを作成し、以下を設定します。

Slack通知イメージ

時刻

ユーザー名

メッセージ種別

内容

DiscordのEmbedに近い形で、Block Kitを使用しています。

注意事項（重要）

.env と service_account.json は 絶対に公開しない

GitHubにpushする前に .gitignore を必ず設定する

Tokenが漏れた場合は 即再発行

よくあるエラー
ModuleNotFoundError
pip install <missing module>

GH013: Push cannot contain secrets

.env

service_account.json

が commit に含まれていないか確認してください。