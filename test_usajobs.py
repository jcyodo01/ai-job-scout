from sources.usajobs import fetch_usajobs

jobs = fetch_usajobs(
    keyword="wildlife",
    location="Utah",
    limit=10
)

print(f"Found {len(jobs)} jobs")

for job in jobs:
    print(job["title"])
    print(job["company"])
    print(job["location"])
    print(job["salary"])
    print(job["url"])
    print()