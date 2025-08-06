import requests
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Adzuna API credentials (Replace with your keys)
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY")

BASE_URL = "https://api.adzuna.com/v1/api/jobs/us/search/1"

def fetch_jobs(query="python developer", location="new york", results=5):
    """
    Fetch job listings from Adzuna API.
    Args:
        query (str): Job title or keyword.
        location (str): Location (city or state).
        results (int): Number of results to fetch.
    Returns:
        list: List of job dictionaries.
    """
    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "results_per_page": results,
        "what": query,
        "where": location,
        "content-type": "application/json"
    }

    response = requests.get(BASE_URL, params=params)
    if response.status_code != 200:
        raise Exception(f"API call failed: {response.status_code}, {response.text}")
    
    data = response.json()
    jobs = []
    for job in data.get("results", []):
        jobs.append({
            "title": job.get("title"),
            "company": job.get("company", {}).get("display_name"),
            "location": job.get("location", {}).get("display_name"),
            "description": job.get("description"),
            "url": job.get("redirect_url")
        })
    return jobs
