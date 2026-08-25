from main import main as collect_jobs
from score_jobs import jobs as _unused
import subprocess


def run():
    print("=== Collecting jobs ===")
    collect_jobs()

    print("\n=== Scoring new jobs ===")
    subprocess.run(["python", "score_jobs.py"], check=True)

    print("\n=== Top jobs ===")
    subprocess.run(["python", "view_jobs.py"], check=True)


if __name__ == "__main__":
    run()
