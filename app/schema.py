from app.db import get_connection


SCHEMA_STATEMENTS = (
    """
    CREATE TABLE IF NOT EXISTS students (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        student_id VARCHAR(64) NOT NULL UNIQUE,
        name VARCHAR(255) NOT NULL,
        dob DATE NOT NULL,
        gender VARCHAR(32) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS pregnant_women (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        pw_id VARCHAR(64) NOT NULL UNIQUE,
        name VARCHAR(255) NOT NULL,
        age INT NOT NULL,
        aadhaar VARCHAR(12) NOT NULL UNIQUE,
        phone VARCHAR(10) NOT NULL UNIQUE,
        address TEXT NOT NULL,
        registration_date DATE NOT NULL,
        status VARCHAR(32) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS children (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        child_code VARCHAR(64) UNIQUE,
        name VARCHAR(255) NOT NULL,
        mother_id VARCHAR(128) NOT NULL,
        age INT NOT NULL,
        weight DECIMAL(8,2) NOT NULL,
        height DECIMAL(8,2) NOT NULL,
        bmi DECIMAL(5,2) NOT NULL,
        vaccination_status VARCHAR(64) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        CONSTRAINT fk_children_mother
            FOREIGN KEY (mother_id) REFERENCES pregnant_women(pw_id)
            ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS attendance (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        entry_id VARCHAR(64) UNIQUE,
        student_code VARCHAR(64) NOT NULL,
        student_name VARCHAR(255) NOT NULL,
        date DATE NOT NULL,
        status VARCHAR(32) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE KEY uq_attendance_student_date (student_code, date)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS ration_stocks (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        entry_code VARCHAR(64) UNIQUE,
        ration_stock_id VARCHAR(64) NOT NULL UNIQUE,
        centre VARCHAR(255) NOT NULL,
        item VARCHAR(128) NOT NULL,
        pw_count DECIMAL(8,2) NOT NULL,
        student_count DECIMAL(8,2) NOT NULL,
        stock_level VARCHAR(32) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """,
)


def init_schema():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        for statement in SCHEMA_STATEMENTS:
            cursor.execute(statement)
        conn.commit()
    finally:
        conn.close()
