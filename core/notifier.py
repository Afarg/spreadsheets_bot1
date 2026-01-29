from config import LOG_POST_CHANNEL_ID


async def post_log(client, record: dict):
    """
    ログ通知を Embed 風 UI で投稿する
    Discord の Embed を意識した Block 構成
    """

    await client.chat_postMessage(
        channel=LOG_POST_CHANNEL_ID,

        # 通知一覧で見える短文（Slack的には重要）
        text=f"📌 New Log ({record['type']})",

        blocks=[
            # ===== ヘッダー（タイトル）=====
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": "📌 New Log",
                },
            },

            # ===== メタ情報（横並び）=====
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": f"*🕒 Time*\n{record['timestamp']}",
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*👤 User*\n{record['username']}",
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*🏷 Type*\n{record['type']}",
                    },
                ],
            },

            # 区切り線
            {"type": "divider"},

            # ===== コンテンツ本体 =====
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*📝 Content*\n{record['content']}",
                },
            },

            # ===== フッター（小さく補足）=====
            {
                "type": "context",
                "elements": [
                    {
                        "type": "mrkdwn",
                        "text": "🗂 Logged by *Log Bot*",
                    }
                ],
            },
        ],
    )
