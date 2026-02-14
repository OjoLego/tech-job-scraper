from typing import List, Dict
from collections import defaultdict


class JobAnalyzer:
    """Analyzes job listing data."""

    @staticmethod
    def filter_by_keyword(jobs: List[Dict], keyword: str) -> List[Dict]:
        return [
            job for job in jobs
            if keyword.lower() in job["title"].lower()
        ]

    @staticmethod
    def filter_by_location(jobs: List[Dict], location: str) -> List[Dict]:
        return [
            job for job in jobs
            if location.lower() in job["location"].lower()
        ]

    @staticmethod
    def group_by_location(jobs: List[Dict]) -> Dict:
        grouped = defaultdict(int)
        for job in jobs:
            grouped[job["location"]] += 1
        return dict(grouped)

    @staticmethod
    def calculate_stats(jobs: List[Dict]) -> Dict:
        total_jobs = len(jobs)

        locations = set(job["location"] for job in jobs)

        return {
            "total_jobs": total_jobs,
            "unique_locations": len(locations)
        }
