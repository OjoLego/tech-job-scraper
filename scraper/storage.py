import csv
import json
from typing import List, Dict


class JobStorage:
    """Handles saving job data to files."""

    @staticmethod
    def save_to_csv(jobs: List[Dict], filename: str) -> None:
        if not jobs:
            return

        keys = jobs[0].keys()

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=keys)
            writer.writeheader()
            writer.writerows(jobs)

    @staticmethod
    def save_to_json(jobs: List[Dict], filename: str) -> None:
        with open(filename, mode="w", encoding="utf-8") as file:
            json.dump(jobs, file, indent=4)
