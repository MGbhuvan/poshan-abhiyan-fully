from mysql.connector import Error
from app.db import execute, fetch_all, fetch_one
from app.errors import AppError

ALLOWED_LEVELS = {"High", "Medium", "Low"}


def list_ration_stocks():
    return fetch_all(
        """
        SELECT entry_code, ration_stock_id, centre, item, pw_count, student_count, stock_level, created_at
        FROM ration_stocks
        ORDER BY created_at DESC
        """
    )


def create_ration_stock(payload: dict):
    ration_stock_id = (payload.get("ration_stock_id") or "").strip()
    centre = (payload.get("centre") or "").strip()
    item = (payload.get("item") or "").strip()
    stock_level = (payload.get("stock_level") or "").strip()

    try:
        pw_count = float(payload.get("pw_count"))
        student_count = float(payload.get("student_count"))
    except (TypeError, ValueError):
        raise AppError("PW count and student count must be valid numbers.")

    if not (ration_stock_id and centre and item and stock_level):
        raise AppError("All ration stock fields are required.")
    if pw_count < 0 or student_count < 0:
        raise AppError("PW count and student count cannot be negative.")
    if stock_level not in ALLOWED_LEVELS:
        raise AppError("Stock level must be High, Medium, or Low.")

    try:
        cursor = execute(
            """
            INSERT INTO ration_stocks
            (entry_code, ration_stock_id, centre, item, pw_count, student_count, stock_level)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            ("", ration_stock_id, centre, item, pw_count, student_count, stock_level),
        )
    except Error as exc:
        if exc.errno == 1062:
            raise AppError(f'Ration stock ID "{ration_stock_id}" already exists.', "CONFLICT", 409)
        raise

    entry_code = f"ENT{str(cursor.lastrowid).zfill(3)}"
    execute("UPDATE ration_stocks SET entry_code = %s WHERE id = %s", (entry_code, cursor.lastrowid))
    return fetch_one(
        """
        SELECT entry_code, ration_stock_id, centre, item, pw_count, student_count, stock_level, created_at
        FROM ration_stocks
        WHERE id = %s
        LIMIT 1
        """,
        (cursor.lastrowid,),
    )


def delete_ration_stock(entry_code: str):
    cursor = execute("DELETE FROM ration_stocks WHERE entry_code = %s", (entry_code,))
    if cursor.rowcount == 0:
        raise AppError(f'Ration stock entry "{entry_code}" not found.', "NOT_FOUND", 404)
