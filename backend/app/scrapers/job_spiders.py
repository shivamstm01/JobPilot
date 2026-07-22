import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class UnifiedJobScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
            "Accept": "application/json"
        }

    def fetch_lever_jobs(self, company_id: str) -> list:
        """Queries Lever public API to fetch real-time jobs with exact application deep links."""
        logger.info(f"Fetching Lever jobs for: {company_id}")
        url = f"https://api.lever.co/v0/postings/{company_id}"
        jobs = []
        try:
            res = requests.get(url, headers=self.headers, timeout=10)
            if res.status_code == 200:
                data = res.json()
                for post in data[:5]:
                    jobs.append({
                        "title": post.get("title"),
                        "company": company_id.upper(),
                        "location": post.get("categories", {}).get("location", "Remote"),
                        "salary": "Market Competitive",
                        "description": (post.get("descriptionPlain", "") or post.get("additionalPlain", ""))[:300] + "...",
                        "skills": [val for val in post.get("categories", {}).values() if val and val != company_id],
                        "applyUrl": post.get("hostedUrl"), # Direct apply link
                        "source": "Lever"
                    })
        except Exception as e:
            logger.error(f"Error scraping Lever for {company_id}: {e}")
        return jobs

    def fetch_greenhouse_jobs(self, company_id: str) -> list:
        """Queries Greenhouse public API to fetch real jobs with direct application URLs."""
        logger.info(f"Fetching Greenhouse jobs for: {company_id}")
        url = f"https://boards-api.greenhouse.io/v1/boards/{company_id}/jobs"
        jobs = []
        try:
            res = requests.get(url, headers=self.headers, timeout=10)
            if res.status_code == 200:
                data = res.json().get("jobs", [])
                for post in data[:5]:
                    jobs.append({
                        "title": post.get("title"),
                        "company": company_id.upper(),
                        "location": post.get("location", {}).get("name", "Remote"),
                        "salary": "Market Competitive",
                        "description": f"Join {company_id.upper()} as a {post.get('title')}. Apply online for more details.",
                        "skills": ["Tech Stack", "System Design", "Cloud Infrastructure"],
                        "applyUrl": post.get("absolute_url"), # Direct apply link
                        "source": "Greenhouse"
                    })
        except Exception as e:
            logger.error(f"Error scraping Greenhouse for {company_id}: {e}")
        return jobs

    def run_all(self) -> list:
        jobs = []
        # Scraping live engineering openings with actual working apply links
        jobs.extend(self.fetch_lever_jobs("lever"))
        jobs.extend(self.fetch_greenhouse_jobs("vercel"))
        jobs.extend(self.fetch_greenhouse_jobs("figma"))
        return jobs
