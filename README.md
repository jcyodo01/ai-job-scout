# AI Job Scout

AI Job Scout is a self-hosted Python application that automatically collects, filters, scores, and reports job listings based on a user's career preferences.

I built this project to experiment with automation, databases, APIs, and locally hosted AI models on my Linux home server.

## Features

* Retrieves job listings from USAJOBS and Remotive
* Stores job data using SQLite
* Filters jobs based on user-defined requirements
* Scores and ranks jobs based on career preferences
* Uses a locally hosted LLM for AI-assisted job analysis
* Generates reports of recommended jobs
* Supports automated daily execution
* Runs entirely on a self-hosted Linux server

## Technologies

* Python
* SQLite
* Ollama / Local LLMs
* USAJOBS API
* Remotive
* Linux
* Cron automation

## Project Structure

* `main.py` — Main application workflow
* `database.py` — SQLite database management
* `sources/` — Job listing sources and API integrations
* `score_jobs.py` — Job filtering and scoring
* `ai_ranker.py` — Local AI-assisted job ranking
* `profile_builder.py` — Creates career preferences used for ranking
* `run_daily.py` — Automated execution and reporting
* `view_jobs.py` — Displays stored job listings

## Setup

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a template and provide your USAJOBS credentials.

The application also requires Ollama and a compatible locally hosted language model for AI-assisted ranking.

## Privacy

API credentials, personal career information, generated reports, logs, and the local SQLite database are excluded from this repository.
