from mysql.connector import Error
from app.db import execute, fetch_all, fetch_one
from app.errors import AppError

ALLOWED_GENDERS = {"Male", "Female", "Other"}


def list_students():
    return fetch_all(
        """
        SELECT student_id, name, dob, gender, created_at
        FROM students
        ORDER BY created_at DESC
        """
    )


def create_student(payload: dict):
    student_id = (payload.get("student_id") or "").strip()
    name = (payload.get("name") or "").strip()
    dob = payload.get("dob")
    gender = (payload.get("gender") or "").strip()

    if not (student_id and name and dob and gender):
        raise AppError("All student fields are required.")
    if gender not in ALLOWED_GENDERS:
        raise AppError("Gender must be Male, Female, or Other.")

    try:
        execute(
            "INSERT INTO students (student_id, name, dob, gender) VALUES (%s, %s, %s, %s)",
            (student_id, name, dob, gender),
        )
    except Error as exc:
        if exc.errno == 1062:
            raise AppError(f'Student ID "{student_id}" already exists.', "CONFLICT", 409)
        raise

    return fetch_one(
        "SELECT student_id, name, dob, gender, created_at FROM students WHERE student_id = %s LIMIT 1",
        (student_id,),
    )


def delete_student(student_id: str):
    cursor = execute("DELETE FROM students WHERE student_id = %s", (student_id,))
    if cursor.rowcount == 0:
        raise AppError(f'Student "{student_id}" not found.', "NOT_FOUND", 404)
