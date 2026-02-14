from scraper.scraper import JobScraper
from scraper.storage import JobStorage
from scraper.analyzer import JobAnalyzer


def main():
    base_url = "https://realpython.github.io/fake-jobs/"

    scraper = JobScraper(base_url)
    jobs = scraper.scrape_all()

    print(f"Scraped {len(jobs)} jobs")

    storage = JobStorage()
    storage.save_to_csv(jobs, "data/jobs.csv")
    storage.save_to_json(jobs, "data/jobs.json")

    analyzer = JobAnalyzer()

    python_jobs = analyzer.filter_by_keyword(jobs, "python")
    print(f"Python jobs: {len(python_jobs)}")

    stats = analyzer.calculate_stats(jobs)
    print("Statistics:", stats)


if __name__ == "__main__":
    main()
