
import sqlite3
import json
from datetime import datetime



DB_NAME = "jobfit.db"


def init_db():
    """Create the database and analysis table."""

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_name TEXT,
            match_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_analysis(
    resume_name,
    score,
    matched_skills,
    missing_skills
):
    """Save analysis results in SQLite."""

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO analyses
        (resume_name, match_score, matched_skills,
         missing_skills, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        resume_name,
        score,
        json.dumps(matched_skills),
        json.dumps(missing_skills),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_history():
    """Retrieve previous analyses."""

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, resume_name, match_score,
               matched_skills, missing_skills, created_at
        FROM analyses
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records
