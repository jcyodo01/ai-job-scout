from database import (
    get_unscored_jobs,
    update_job_score
)

from ai_ranker import score_job


jobs = get_unscored_jobs()

print(f"Scoring {len(jobs)} jobs...")

for job in jobs:

    job_id, title, company, location, description = job

    result = score_job(
        title,
        company,
        location,
        description
    )

    update_job_score(
        job_id,
        result["score"],
        result["reason"],
        result["priority"]
    )

    print(
        f"{title} -> {result['score']}"
    )

print("Done.")
