"""
Slack 処理と Sheets 書き込みを分離するためのキュー管理
"""
import asyncio
from sheets.client import SheetClient
from config import COLUMN_SCHEMA

_queue = []
_sheet = SheetClient()


def enqueue(record: dict):
    _queue.append(record)


def undo_last():
    _sheet.delete_last_row()


def _map_to_row(record: dict) -> list:
    return [record.get(col, "") for col in COLUMN_SCHEMA]


async def flush_loop():
    """
    5秒ごとにキューを確認し Sheets に書き込む
    """
    while True:
        await asyncio.sleep(5)

        if not _queue:
            continue

        record = _queue.pop(0)
        row = _map_to_row(record)

        try:
            _sheet.append(row)
            print("[Sheets] appended:", row)
        except Exception as e:
            _queue.insert(0, record)
            print("[Sheets ERROR]", e)
