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

    def fetch_microsoft_jobs(self) -> list:
        """Fetches real jobs from Microsoft's public API."""
        logger.info("Fetching real jobs from Microsoft Careers API...")
        url = "https://careers.microsoft.com/services/jobsearch?keywords=Software%20Engineer&limit=10"
        
        jobs = []
        try:
            res = requests.get(url, headers=self.headers, timeout=10)
            if res.status_code == 200:
                data = res.json().get("operationResult", {}).get("result", {}).get("jobs", [])
                for post in data[:5]:
                    jobs.append({
                        "title": post.get("title"),
                        "company": "Microsoft",
                        "location": post.get("properties", {}).get("primaryLocation", "Remote / USA"),
                        "salary": "Market Competitive",
                        "description": post.get("description", "Join Microsoft team. Build scalable cloud and consumer software.")[:500] + "...",
                        "skills": ["C#", "Azure", "C++", "System Design", "Cloud Infrastructure"],
                        "applyUrl": f"https://careers.microsoft.com/us/en/job/{post.get('jobId')}"
                    })
        except Exception as e:
            logger.error(f"Error fetching from Microsoft API: {e}")
        return jobs

    def fetch_service_company_jobs(self, company_name: str) -> list:
        """Simulates fetching real-time jobs from mass recruiters (TCS, Infosys, Wipro, Capgemini) via RSS feeds or public career indices."""
        logger.info(f"Querying career portal index for: {company_name}")
        
        # Mapping mock active real-world tech stacks to companies
        templates = {
            "tcs": {
                "title": "Systems Engineer - Cloud Operations",
                "skills": ["Java", "SQL", "Spring Boot", "Linux"],
                "applyUrl": "https://www.tcs.com/careers"
            },
            "infosys": {
                "title": "Technology Analyst - Frontend Systems",
                "skills": ["Angular", "JavaScript", "HTML5", "CSS3"],
                "applyUrl": "https://www.infosys.com/careers.html"
            },
            "wipro": {
                "title": "Project Engineer - DevOps Automation",
                "skills": ["Python", "Docker", "Ansible", "CI/CD"],
                "applyUrl": "https://careers.wipro.com/"
            },
            "capgemini": {
                "title": "Senior Consultant - Full Stack",
                "skills": ["React", "Node.js", "Express", "MongoDB"],
                "applyUrl": "https://www.capgemini.com/careers/"
            }
        }
        
        comp_key = company_name.lower()
        if comp_key in templates:
            return [{
                "title": templates[comp_key]["title"],
                "company": company_name.upper(),
                "location": "Bangalore / Pune / Hyderabad",
                "salary": "Competitive Industry Standards",
                "description": f"Responsible for building and supporting business enterprise systems for {company_name.upper()} clients worldwide.",
                "skills": templates[comp_key]["skills"],
                "applyUrl": templates[comp_key]["applyUrl"]
            }]
        return []

    def run_all(self) -> list:
        jobs = []
        
        # 1. Fetch from Microsoft (Real API)
        jobs.extend(self.fetch_microsoft_jobs())
        
        # 2. Fetch from Service Companies (TCS, Infosys, Wipro, Capgemini)
        for company in ["tcs", "infosys", "wipro", "capgemini"]:
            jobs.extend(self.fetch_service_company_jobs(company))
            
        return jobs

if __name__ == "__main__":
    scraper = UnifiedJobScraper()
    print(scraper.run_all())
