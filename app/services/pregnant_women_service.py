import re
from mysql.connector import Error
from app.db import execute, fetch_all, fetch_one
from app.errors import AppError

ALLOWED_STATUS = {"Pending", "Delivered"}


def _valid_year(date_str: str):
    try:
        year = int(str(date_str)[:4])
    except ValueError:
        return False
    return 2020 <= year <= 2026


def _validate(payload: dict, path_pw_id: str | None = None):
    pw_id = (payload.get("pw_id") or "").strip().upper()
    name = (payload.get("name") or "").strip()
    aadhaar = (payload.get("aadhaar") or "").strip()
    phone = (payload.get("phone") or "").strip()
    address = (payload.get("address") or "").strip()
    registration_date = payload.get("registration_date")
    status = (payload.get("status") or "").strip()

    try:
        age = int(payload.get("age"))
    except (TypeError, ValueError):
        raise AppError("Age must be a valid number.")

    if not all([pw_id, name, aadhaar, phone, address, registration_date, status]):
        raise AppError("All pregnant women fields are required.")
    if path_pw_id and path_pw_id != pw_id:
        raise AppError("PW ID in path and body must match.")
    if not re.fullmatch(r"PW\d+", pw_id):
        raise AppError('PW ID must be "PW" followed by digits.')
    if not (18 <= age <= 50):
        raise AppError("Age must be between 18 and 50.")
    if not re.fullmatch(r"\d{12}", aadhaar):
        raise AppError("Aadhaar must be exactly 12 digits.")
    if not re.fullmatch(r"[6-9]\d{9}", phone):
        raise AppError("Phone must be 10 digits and start with 6-9.")
    if not _valid_year(str(registration_date)):
        raise AppError("Registration date must be between 2020 and 2026.")
    if status not in ALLOWED_STATUS:
        raise AppError("Status must be Pending or Delivered.")

    return {
        "pw_id": pw_id,
        "name": name,
        "age": age,
        "aadhaar": aadhaar,
        "phone": phone,
        "address": address,
        "registration_date": registration_date,
        "status": status,
    }


def list_pregnant_women():
    return fetch_all(
        """
        SELECT pw_id, name, age, aadhaar, phone, address, registration_date, status, created_at
        FROM pregnant_women
        ORDER BY created_at DESC
        """
    )


def create_pregnant_woman(payload: dict):
    p = _validate(payload)
    try:
        execute(
            """
            INSERT INTO pregnant_women
            (pw_id, name, age, aadhaar, phone, address, registration_date, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                p["pw_id"],
                p["name"],
                p["age"],
                p["aadhaar"],
                p["phone"],
                p["address"],
                p["registration_date"],
                p["status"],
            ),
        )
    except Error as exc:
        if exc.errno == 1062:
            raise AppError("PW ID, Aadhaar, or phone already exists.", "CONFLICT", 409)
        raise

    return fetch_one(
        """
        SELECT pw_id, name, age, aadhaar, phone, address, registration_date, status, created_at
        FROM pregnant_women
        WHERE pw_id = %s
        LIMIT 1
        """,
        (p["pw_id"],),
    )


def update_pregnant_woman(path_pw_id: str, payload: dict):
    p = _validate(payload, path_pw_id)
    try:
        cursor = execute(
            """
            UPDATE pregnant_women
            SET name = %s, age = %s, aadhaar = %s, phone = %s, address = %s, registration_date = %s, status = %s
            WHERE pw_id = %s
            """,
            (
                p["name"],
                p["age"],
                p["aadhaar"],
                p["phone"],
                p["address"],
                p["registration_date"],
                p["status"],
                path_pw_id,
            ),
        )
    except Error as exc:
        if exc.errno == 1062:
            raise AppError("Aadhaar or phone already exists.", "CONFLICT", 409)
        raise

    if cursor.rowcount == 0:
        raise AppError(f'PW record "{path_pw_id}" not found.', "NOT_FOUND", 404)

    return fetch_one(
        """
        SELECT pw_id, name, age, aadhaar, phone, address, registration_date, status, created_at
        FROM pregnant_women
        WHERE pw_id = %s
        LIMIT 1
        """,
        (path_pw_id,),
    )


def delete_pregnant_woman(pw_id: str):
    cursor = execute("DELETE FROM pregnant_women WHERE pw_id = %s", (pw_id,))
    if cursor.rowcount == 0:
        raise AppError(f'PW record "{pw_id}" not found.', "NOT_FOUND", 404)
