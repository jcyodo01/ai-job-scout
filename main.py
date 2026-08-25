# job-scout/main.py
import json
from pathlib import Path

from database import init_db, insert_job
from sources.remotive import fetch_remotive_jobs
from sources.usajobs import fetch_usajobs

PROFILE_PATH = Path("career_profile.json")

def load_profile():
    try:
        if PROFILE_PATH.exists():
            return json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        logging.error(f"Profile file not found: {PROFILE_PATH}")
    
    return {
        "preferred_roles": ["intern"],
        "acceptable_roles": ["Help Desk", "Park Ranger", "GIS Technician"],
        "preferred_locations": ["Utah", "Remote"]
    }

def save_jobs(jobs):
    try:
        for job in jobs:
            insert_job(job)
    except Exception as e:
        logging.error(f"Error saving job: {e}")

def get_search_terms(profile):
    terms = []

    terms.extend(profile.get("preferred_roles", []))
    terms.extend(profile.get("acceptable_roles", []))

    cleaned = []

    for term in terms:
        if isinstance(term, str) and term.strip():
            cleaned.append(term.strip())

    return list(dict.fromkeys(cleaned))

def main():
    init_db()

    profile = load_profile()
    search_terms = get_search_terms(profile)

    logging.info("Using search terms:")
    for term in search_terms:
        logging.info(f"- {term}")

    logging.info("\nFetching Remotive jobs...")

    total_remotive = 0

    for term in search_terms[:5]:
        try:
            jobs = fetch_remotive_jobs(search_term=term, limit=10)
            save_jobs(jobs)
            total_remotive += len(jobs)
            logging.info(f"Remotive '{term}': {len(jobs)} jobs")
        except Exception as e:
            logging.error(f"Error fetching Remotive jobs for term '{term}': {e}")

    logging.info(f"Saved/checking {total_remotive} Remotive jobs.")

    logging.info("\nFetching USAJOBS...")

    total_usajobs = 0

    for term in search_terms:
        try:
            jobs = fetch_usajobs(keyword=term, location="Utah", limit=10)
            save_jobs(jobs)
            total_usajobs += len(jobs)
            logging.info(f"USAJOBS '{term}': {len(jobs)} jobs")
        except Exception as e:
            logging.error(f"Error fetching USAJOBS for term '{term}': {e}")

    logging.info(f"Saved/checking {total_usajobs} USAJOBS jobs.")
    logging.info("Done.")

if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO)
    main()