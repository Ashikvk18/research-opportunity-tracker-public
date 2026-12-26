from datetime import date

from app.scrapers.github_intl_research import GitHubIntlResearchScraper
from app.scrapers.reufinder import REUFinderIntlScraper


def test_github_scraper_parse_row():
    scraper = GitHubIntlResearchScraper(None)
    cells = [
        "[ASU Summer Research Initiative (SURI)](https://example.com/suri)",
        "February 02, 2026",
        "Open to global applicants; 8-week summer research program; $5,000 stipend",
    ]
    opp = scraper._parse_row(cells, "North America")
    assert opp is not None
    assert opp["title"] == "ASU Summer Research Initiative (SURI)"
    assert opp["url"] == "https://example.com/suri"
    assert opp["deadline"] == date(2026, 2, 2)
    assert opp["location"] == "North America"
    assert opp["visa_eligibility"] == "Open to international students"


def test_github_scraper_parse_row_without_link():
    scraper = GitHubIntlResearchScraper(None)
    cells = ["No Link Program", "TBD", "comment"]
    assert scraper._parse_row(cells, "Europe") is None


def test_reufinder_parse_deadline():
    scraper = REUFinderIntlScraper(None)
    assert scraper._parse_deadline("January 29, 2027") == date(2027, 1, 29)
    assert scraper._parse_deadline("TBD for 2027") is None
    assert scraper._parse_deadline(None) is None
