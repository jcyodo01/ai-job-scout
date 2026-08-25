import json
import requests
from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma3:4b"

RESUME_PATH = Path("resume.txt")
PROFILE_PATH = Path("career_profile.json")


def build_profile():
    resume_text = RESUME_PATH.read_text(encoding="utf-8")

    prompt = f"""
You are a career profile builder.

Read Carter's resume and create a job-search profile for an AI job-ranking system.

Return ONLY valid JSON.

Use this exact structure:

{{
  "preferred_roles": [],
  "acceptable_roles": [],
  "avoid_roles": [],
  "preferred_locations": ["Utah", "Remote"],
  "education_level": "",
  "experience_level": "",
  "strengths": [],
  "weaknesses_or_gaps": [],
  "boost_keywords": [],
  "penalty_keywords": [],
  "degree_status": "",
  "scoring_notes": ""
}}

Important:
- Carter does not have a completed bachelor's degree yet.
- Do not invent experience.
- Favor jobs Carter could realistically apply for now.
- Boost entry-level, technician, internship, government, IT, wildlife, fisheries, GIS, and outdoor-related jobs.
- Penalize senior, manager, director, master's degree, PhD, and bachelor's-required jobs.

Resume:
{resume_text[:8000]}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=180
    )

    response.raise_for_status()

    text = response.json()["response"].strip()
    profile = json.loads(text)

    PROFILE_PATH.write_text(
        json.dumps(profile, indent=2),
        encoding="utf-8"
    )

    print("Career profile created:")
    print(PROFILE_PATH)
    print(json.dumps(profile, indent=2))


if __name__ == "__main__":
    build_profile()
