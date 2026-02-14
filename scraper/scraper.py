import requests
import time
from bs4 import BeautifulSoup
from urllib.robotparser import RobotFileParser
from typing import List, Dict


class JobScraper:
    """Scrapes job listings from a job board."""

    def __init__(self, base_url: str, delay: float = 1.0):
        self.base_url = base_url
        self.delay = delay
        self.headers = {
            "User-Agent": "Mozilla/5.0 (compatible; JobScraper/1.0)"
        }

        self.robot_parser = RobotFileParser()
        self.robot_parser.set_url(f"{self.base_url}/robots.txt")
        try:
            self.robot_parser.read()
        except Exception:
            print("Warning: Could not read robots.txt")

    def can_scrape(self, url: str) -> bool:
        """Check robots.txt permissions."""
        return self.robot_parser.can_fetch("*", url)

    def scrape_page(self, url: str) -> str:
        """Fetch and return HTML content."""
        if not self.can_scrape(url):
            raise PermissionError("Scraping not allowed by robots.txt")

        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            time.sleep(self.delay)
            return response.text
        except requests.RequestException as e:
            print(f"Network error: {e}")
            return ""

    def extract_job_data(self, html: str) -> List[Dict]:
        """Extract job details from HTML."""
        soup = BeautifulSoup(html, "lxml")
        jobs = []

        job_cards = soup.find_all("div", class_="card-content")

        for card in job_cards:
            try:
                title = card.find("h2", class_="title").get_text(strip=True)
                company = card.find("h3", class_="company").get_text(strip=True)
                location = card.find("p", class_="location").get_text(strip=True)

                jobs.append({
                    "title": title,
                    "company": company,
                    "location": location,
                    "salary": None,
                    "skills": []
                })
            except AttributeError:
                continue

        return jobs

    def scrape_all(self, max_pages: int = 1) -> List[Dict]:
        """Scrape multiple pages."""
        all_jobs = []

        for page in range(1, max_pages + 1):
            url = self.base_url
            html = self.scrape_page(url)
            if html:
                jobs = self.extract_job_data(html)
                all_jobs.extend(jobs)

        return all_jobs
