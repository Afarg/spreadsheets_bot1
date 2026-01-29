"""
Slack の UI（使い方説明・操作ドロップダウン）を管理する
"""

from config import ALLOWED_CHANNEL_ID


async def initialize_ui(client):
    """
    Bot 起動時に UI を必ず最新状態にする
    """

    # チャンネルの直近メッセージを取得
    history = await client.conversations_history(
        channel=ALLOWED_CHANNEL_ID,
        limit=100
    )

    # 過去の説明・操作 UI を削除
    for msg in history["messages"]:
        # Bot 投稿のみ対象
        if msg.get("bot_id"):
            text = msg.get("text", "")
            if (
                "【Log Bot の使い方】" in text
                or "typeを選択してください" in text
            ):
                await client.chat_delete(
                    channel=ALLOWED_CHANNEL_ID,
                    ts=msg["ts"]
                )

    # 新しい使い方説明を投稿
    guide = await client.chat_postMessage(
        channel=ALLOWED_CHANNEL_ID,
        text="【Log Bot の使い方】",
        blocks=[
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": (
                        "📌 *Log Bot の使い方*\n\n"
                        "1️⃣ 下のメニューから type を選択\n"
                        "2️⃣ 内容を入力\n"
                        "3️⃣ 自動でスプレッドシートに記録\n\n"
                        "🔁 何度でも利用できます"
                    )
                }
            }
        ],
    )

    # 説明文をピン留め
    await client.pins_add(
        channel=ALLOWED_CHANNEL_ID,
        timestamp=guide["ts"]
    )

    # 操作用ドロップダウン（1つだけ）
    await client.chat_postMessage(
        channel=ALLOWED_CHANNEL_ID,
        text="typeを選択してください",
        blocks=[
            {
                "type": "section",
                "text": {"type": "mrkdwn", "text": "*typeを選択してください*"},
                "accessory": {
                    "type": "static_select",
                    "action_id": "type_select",
                    "options": [
                        {"text": {"type": "plain_text", "text": "A"}, "value": "A"},
                        {"text": {"type": "plain_text", "text": "B"}, "value": "B"},
                        {"text": {"type": "plain_text", "text": "C"}, "value": "C"},
                    ],
                },
            }
        ],
    )
