import os
import requests
from dotenv import load_dotenv

load_dotenv()

USAJOBS_URL = "https://data.usajobs.gov/api/search"


def is_utah_job(location_text):
    return "Utah" in location_text

def fetch_usajobs(keyword="IT Specialist", location="Utah", limit=25):
    email = os.getenv("USAJOBS_EMAIL")
    api_key = os.getenv("USAJOBS_API_KEY")

    if not email or not api_key:
        raise ValueError("Missing USAJOBS_EMAIL or USAJOBS_API_KEY in .env")

    headers = {
        "Host": "data.usajobs.gov",
        "User-Agent": email,
        "Authorization-Key": api_key,
    }

    params = {
        "Keyword": keyword,
        "LocationName": location,
        "ResultsPerPage": limit,
    }

    response = requests.get(
        USAJOBS_URL,
        headers=headers,
        params=params,
        timeout=30
    )

    response.raise_for_status()
    data = response.json()

    items = data.get("SearchResult", {}).get("SearchResultItems", [])

    jobs = []

    for item in items:
        matched = item.get("MatchedObjectDescriptor", {})

        position_id = matched.get("PositionID")
        title = matched.get("PositionTitle")
        company = matched.get("OrganizationName")
        url = matched.get("PositionURI")
        date_posted = matched.get("PublicationStartDate")

        locations = matched.get("PositionLocation", [])
        location_text = ", ".join(
            loc.get("LocationName", "")
            for loc in locations
            if loc.get("LocationName")
        )

        salary = matched.get("PositionRemuneration", [])
        salary_text = ""

        if salary:
            salary_item = salary[0]
            minimum = salary_item.get("MinimumRange")
            maximum = salary_item.get("MaximumRange")
            rate = salary_item.get("RateIntervalCode")

            salary_text = f"{minimum} - {maximum} {rate}"

        description = matched.get("QualificationSummary") or matched.get("UserArea", {}).get("Details", {}).get("JobSummary", "")

        if not is_utah_job(location_text):
            continue

        job = {
            "source": "USAJOBS",
            "source_job_id": position_id,
            "title": title,
            "company": company,
            "location": location_text,
            "job_type": None,
            "salary": salary_text,
            "url": url,
            "description": description,
            "date_posted": date_posted,
        }

        if job["title"] and job["url"]:
            jobs.append(job)

    return jobs
