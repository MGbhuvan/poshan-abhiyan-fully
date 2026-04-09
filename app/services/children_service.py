from app.db import execute, fetch_all, fetch_one
from app.errors import AppError

ALLOWED_VACCINATION = {"Complete", "Partial", "Not Done"}


def list_children():
    return fetch_all(
        """
        SELECT child_code, name, mother_id, age, weight, height, bmi, vaccination_status, created_at
        FROM children
        ORDER BY created_at DESC
        """
    )


def create_child(payload: dict):
    name = (payload.get("name") or "").strip()
    mother_id = (payload.get("mother_id") or "").strip()
    vaccination_status = (payload.get("vaccination_status") or "").strip()

    try:
        age = int(payload.get("age"))
        weight = float(payload.get("weight"))
        height = float(payload.get("height"))
    except (TypeError, ValueError):
        raise AppError("Age, weight, and height must be valid numbers.")

    if not (name and mother_id and vaccination_status):
        raise AppError("All child fields are required.")
    if age <= 0 or weight <= 0 or height <= 0:
        raise AppError("Age, weight, and height must be greater than 0.")
    if vaccination_status not in ALLOWED_VACCINATION:
        raise AppError("Invalid vaccination status.")

    bmi = round(weight / ((height / 100) ** 2), 1)

    cursor = execute(
        """
        INSERT INTO children (child_code, name, mother_id, age, weight, height, bmi, vaccination_status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """,
        ("", name, mother_id, age, weight, height, bmi, vaccination_status),
    )
    child_code = f"CH{str(cursor.lastrowid).zfill(3)}"
    execute("UPDATE children SET child_code = %s WHERE id = %s", (child_code, cursor.lastrowid))

    return fetch_one(
        """
        SELECT child_code, name, mother_id, age, weight, height, bmi, vaccination_status, created_at
        FROM children
        WHERE id = %s
        LIMIT 1
        """,
        (cursor.lastrowid,),
    )


def delete_child(child_code: str):
    cursor = execute("DELETE FROM children WHERE child_code = %s", (child_code,))
    if cursor.rowcount == 0:
        raise AppError(f'Child record "{child_code}" not found.', "NOT_FOUND", 404)
