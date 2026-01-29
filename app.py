"""
Slack のイベントを受け取り
/log /undo を制御するメインファイル（ver0_6）
"""

# 非同期処理を扱うための標準ライブラリ
import asyncio

# Slack Bolt の Async 版アプリ
from slack_bolt.async_app import AsyncApp

# Socket Mode（Webhook 不要）
from slack_bolt.adapter.socket_mode.aiohttp import AsyncSocketModeHandler

# 環境変数・設定値をまとめたファイル
from config import SLACK_BOT_TOKEN, SLACK_APP_TOKEN, ALLOWED_CHANNEL_ID

# UI 初期化処理（説明文・ドロップダウン管理）
from core.ui import initialize_ui

# Sheets 書き込み用キュー
from core.queue import enqueue, flush_loop, undo_last

# Slack → Sheets 用データ整形
from core.record import build_record

# 別チャンネル通知
from core.notifier import post_log


# Async Slack App を初期化
# 同期版 App では asyncio と相性が悪いため AsyncApp を使う
app = AsyncApp(token=SLACK_BOT_TOKEN)


@app.command("/log")
async def log_command(ack, body, client):
    """
    /log コマンド
    UI は常に固定なので、案内のみ行う
    """
    # Slack の仕様上、3秒以内に必ず ACK
    await ack()

    # 指定チャンネル以外は拒否
    if body["channel_id"] != ALLOWED_CHANNEL_ID:
        await client.chat_postMessage(
            channel=body["channel_id"],
            text="このチャンネルでは /log は使用できません"
        )
        return

    # UX向上のためのガイドメッセージ
    await client.chat_postMessage(
        channel=body["channel_id"],
        text="下に固定されている操作メニューから入力してください 👇"
    )


@app.action("type_select")
async def handle_type_select(ack, body, client):
    """
    ドロップダウン選択時の処理
    """
    # UI操作イベントも必ず ACK
    await ack()

    # 選択された type（A / B / C）を取得
    record_type = body["actions"][0]["selected_option"]["value"]

    # Modal（入力フォーム）を開く
    await client.views_open(
        trigger_id=body["trigger_id"],
        view={
            "type": "modal",
            "callback_id": "content_modal",
            # type を後続処理に渡すため保持
            "private_metadata": record_type,
            "title": {"type": "plain_text", "text": "内容入力"},
            "submit": {"type": "plain_text", "text": "送信"},
            "blocks": [
                {
                    "type": "input",
                    "block_id": "content_block",
                    "element": {
                        "type": "plain_text_input",
                        "action_id": "content_input",
                        "multiline": True,
                    },
                    "label": {"type": "plain_text", "text": "content"},
                }
            ],
        },
    )


@app.view("content_modal")
async def handle_modal(ack, body, client):
    """
    Modal 送信後の処理
    """
    # Modal は最優先で ACK
    await ack()

    # Slack から受け取った情報を record に変換
    record = build_record(
        user=body["user"]["username"],
        record_type=body["view"]["private_metadata"],
        content=body["view"]["state"]["values"]
        ["content_block"]["content_input"]["value"],
    )

    # Sheets への書き込みはキューに積むだけ（非同期）
    enqueue(record)

    # 別チャンネルへ Embed 形式で通知
    await post_log(client, record)

    # ユーザー本人へ完了通知
    msg = await client.chat_postMessage(
        channel=body["user"]["id"],
        text="記録しました ✅"
    )

    # 一定時間後に削除（チャンネルを汚さない）
    await asyncio.sleep(10)
    await client.chat_delete(channel=msg["channel"], ts=msg["ts"])


@app.command("/undo")
async def undo_command(ack, body, client):
    """
    /undo コマンド
    直近の Sheets レコードを削除
    """
    await ack()

    if body["channel_id"] == ALLOWED_CHANNEL_ID:
        undo_last()
        await client.chat_postMessage(
            channel=body["channel_id"],
            text="直近のログを削除しました"
        )


async def main():
    """
    アプリ起動時のエントリーポイント
    """
    # Sheets 書き込みループを起動
    asyncio.create_task(flush_loop())

    # UI を必ず初期化（←今回の肝）
    await initialize_ui(app.client)

    # Socket Mode 起動
    handler = AsyncSocketModeHandler(app, SLACK_APP_TOKEN)
    await handler.start_async()


# python app.py で実行されたときのみ起動
if __name__ == "__main__":
    asyncio.run(main())
