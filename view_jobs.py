from database import get_connection
from pathlib import Path
from datetime import date


def build_report(limit=25):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, ai_score, apply_priority, title, company, location,
           source, salary, ai_reason, url
    FROM jobs
    WHERE ai_score IS NOT NULL
    ORDER BY ai_score DESC
    LIMIT ?
    """, (limit,))

    jobs = cursor.fetchall()
    conn.close()

    lines = []
    lines.append(f"=== TOP JOBS REPORT: {date.today()} ===\n")

    for job in jobs:
        job_id, score, priority, title, company, location, source, salary, reason, url = job

        if location and len(location) > 160:
            location = location[:160] + "..."

        lines.append(f"[{job_id}] Score: {score} | Priority: {priority}")
        lines.append(f"Title: {title}")
        lines.append(f"Company: {company}")
        lines.append(f"Location: {location}")
        lines.append(f"Source: {source}")
        lines.append(f"Salary: {salary}")
        lines.append(f"Reason: {reason}")
        lines.append(f"URL: {url}")
        lines.append("-" * 80)

    return "\n".join(lines)


def save_daily_report():
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    report_text = build_report()
    report_path = reports_dir / f"{date.today()}.txt"

    report_path.write_text(report_text, encoding="utf-8")

    print(report_text)
    print(f"\nSaved report to: {report_path}")


if __name__ == "__main__":
    save_daily_report()