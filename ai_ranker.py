import requests
import json
import re
from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/generate"

def load_career_profile():
    profile_path = Path("career_profile.json")

    if not profile_path.exists():
        return {
            "preferred_roles": ["IT Support", "Fisheries Technician", "Wildlife Technician"],
            "acceptable_roles": ["Help Desk", "Park Ranger", "GIS Technician"],
            "avoid_roles": ["Senior", "Manager", "Director"],
            "preferred_locations": ["Utah", "Remote"],
            "degree_status": "No completed bachelor's degree yet",
            "scoring_notes": "Favor entry-level jobs that do not require a degree."
        }

    return json.loads(profile_path.read_text(encoding="utf-8"))

def extract_json(text):
    try:
        return json.loads(text)
    except Exception:
        pass

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            pass

    return None


def score_job(title, company, location, description):
    if description is None:
        description = ""

    profile = load_career_profile()
    prompt = f"""
You are a job scoring assistant.

Score this job for Carter.

Carter preferences:

Career Profile:
{json.dumps(profile, indent=2)}

Return ONLY valid JSON.
Do not use markdown.
Do not explain outside the JSON.

Use exactly this format:

{{
  "score": 85,
  "priority": "high",
  "reason": "Short explanation here."
}}

Job:
Title: {title}
Company: {company}
Location: {location}
Description: {description[:3000]}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "gemma3:4b",
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=120
    )

    response.raise_for_status()

    text = response.json().get("response", "").strip()

    result = extract_json(text)

    if result is None:
        print("Could not parse AI response:")
        print(text)

        return {
            "score": 50,
            "priority": "medium",
            "reason": "Could not parse model response."
        }

    return {
        "score": int(result.get("score", 50)),
        "priority": result.get("priority", "medium"),
        "reason": result.get("reason", "No reason provided.")
    }