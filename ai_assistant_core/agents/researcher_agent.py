from frontend.streamlit_app.utils.job_fetcher import fetch_jobs

class ResearcherAgent:
    def __init__(self):
        pass

    def search_jobs(self, query="software engineer", location="new york", results=5):
        """
        Fetch job listings using the job_fetcher (Adzuna API).
        Returns a list of job dicts.
        """
        jobs = fetch_jobs(query, location, results)
        return jobs
