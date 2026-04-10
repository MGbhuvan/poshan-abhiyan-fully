from mysql.connector import Error
from app.db import execute, fetch_all, fetch_one
from app.errors import AppError

ALLOWED_STATUS = {"Present", "Absent", "Not Marked"}


def list_attendance():
    return fetch_all(
        """
        SELECT entry_id, student_code, student_name, date, status, created_at
        FROM attendance
        ORDER BY created_at DESC
        """
    )


def create_attendance(payload: dict):
    student_code = (payload.get("student_code") or "").strip()
    student_name = (payload.get("student_name") or "").strip()
    date = payload.get("date")

    if not (student_code and student_name and date):
        raise AppError("Student code, student name, and date are required.")

    try:
        cursor = execute(
            """
            INSERT INTO attendance (entry_id, student_code, student_name, date, status)
            VALUES (%s, %s, %s, %s, %s)
            """,
            ("", student_code, student_name, date, "Not Marked"),
        )
    except Error as exc:
        if exc.errno == 1062:
            raise AppError(
                f'Attendance for student "{student_code}" on "{date}" already exists.',
                "CONFLICT",
                409,
            )
        raise

    entry_id = f"AT{str(cursor.lastrowid).zfill(4)}"
    execute("UPDATE attendance SET entry_id = %s WHERE id = %s", (entry_id, cursor.lastrowid))
    return fetch_one(
        """
        SELECT entry_id, student_code, student_name, date, status, created_at
        FROM attendance
        WHERE id = %s
        LIMIT 1
        """,
        (cursor.lastrowid,),
    )


def patch_attendance(entry_id: str, status: str):
    if status not in ALLOWED_STATUS:
        raise AppError("Status must be Present, Absent, or Not Marked.")

    cursor = execute("UPDATE attendance SET status = %s WHERE entry_id = %s", (status, entry_id))
    if cursor.rowcount == 0:
        raise AppError(f'Attendance entry "{entry_id}" not found.', "NOT_FOUND", 404)

    return fetch_one(
        """
        SELECT entry_id, student_code, student_name, date, status, created_at
        FROM attendance
        WHERE entry_id = %s
        LIMIT 1
        """,
        (entry_id,),
    )


def delete_attendance(entry_id: str):
    cursor = execute("DELETE FROM attendance WHERE entry_id = %s", (entry_id,))
    if cursor.rowcount == 0:
        raise AppError(f'Attendance entry "{entry_id}" not found.', "NOT_FOUND", 404)
