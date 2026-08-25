import requests


REMOTIVE_URL = "https://remotive.com/api/remote-jobs"


def fetch_remotive_jobs(search_term="python", limit=25):
    params = {
        "search": search_term,
        "limit": limit,
    }

    response = requests.get(REMOTIVE_URL, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()
    raw_jobs = data.get("jobs", [])

    jobs = []

    for item in raw_jobs:
        job = {
            "source": "Remotive",
            "source_job_id": str(item.get("id")),
            "title": item.get("title"),
            "company": item.get("company_name"),
            "location": item.get("candidate_required_location"),
            "job_type": item.get("job_type"),
            "salary": item.get("salary"),
            "url": item.get("url"),
            "description": item.get("description"),
            "date_posted": item.get("publication_date"),
        }

        if job["title"] and job["url"]:
            jobs.append(job)

    return jobs
