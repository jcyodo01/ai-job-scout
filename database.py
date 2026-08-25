import sqlite3
from pathlib import Path

DB_PATH = Path("jobs.db")


def get_top_jobs(limit=20):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        title,
        company,
        location,
        ai_score,
        apply_priority
    FROM jobs
    WHERE ai_score IS NOT NULL
    ORDER BY ai_score DESC
    LIMIT ?
    """, (limit,))

    jobs = cursor.fetchall()
    conn.close()

    return jobs

def update_job_score(job_id, score, reason, priority):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE jobs
    SET
        ai_score = ?,
        ai_reason = ?,
        apply_priority = ?
    WHERE id = ?
    """, (
        score,
        reason,
        priority,
        job_id
    ))

    conn.commit()
    conn.close()

def get_unscored_jobs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        title,
        company,
        location,
        description
    FROM jobs
    WHERE ai_score IS NULL
    """)

    jobs = cursor.fetchall()
    conn.close()

    return jobs

def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        source TEXT NOT NULL,
        source_job_id TEXT,
        title TEXT NOT NULL,
        company TEXT,
        location TEXT,
        job_type TEXT,
        salary TEXT,
        url TEXT NOT NULL UNIQUE,

        description TEXT,
        date_posted TEXT,
        date_found TEXT DEFAULT CURRENT_TIMESTAMP,

        ai_score INTEGER,
        ai_reason TEXT,
        apply_priority TEXT,

        status TEXT DEFAULT 'new'
    )
    """)

    conn.commit()
    conn.close()


def insert_job(job):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO jobs (
        source,
        source_job_id,
        title,
        company,
        location,
        job_type,
        salary,
        url,
        description,
        date_posted
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        job.get("source"),
        job.get("source_job_id"),
        job.get("title"),
        job.get("company"),
        job.get("location"),
        job.get("job_type"),
        job.get("salary"),
        job.get("url"),
        job.get("description"),
        job.get("date_posted"),
    ))

    conn.commit()
    conn.close()


def get_all_jobs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, title, company, location, source, url, ai_score, status
    FROM jobs
    ORDER BY date_found DESC
    """)

    jobs = cursor.fetchall()
    conn.close()
    return jobs


def print_jobs():
    jobs = get_all_jobs()

    if not jobs:
        print("No jobs found yet.")
        return

    for job in jobs:
        job_id, title, company, location, source, url, ai_score, status = job
        print(f"[{job_id}] {title}")
        print(f"    Company: {company}")
        print(f"    Location: {location}")
        print(f"    Source: {source}")
        print(f"    Score: {ai_score}")
        print(f"    Status: {status}")
        print(f"    URL: {url}")
        print()
