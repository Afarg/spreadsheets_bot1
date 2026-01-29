"""
Slack から受け取った情報を
スプレッドシート1行分のデータに変換するファイル
"""
from datetime import datetime
import pytz

# 日本時間
JST = pytz.timezone("Asia/Tokyo")


def build_record(user: str, record_type: str, content: str) -> dict:
    """
    スプレッドシート1行分のデータを生成する
    """
    return {
        "timestamp": datetime.now(JST).strftime("%Y-%m-%d %H:%M:%S"),
        "username": user,
        "type": record_type,
        "content": content,
    }
