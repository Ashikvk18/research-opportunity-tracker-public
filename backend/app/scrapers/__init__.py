from app.scrapers.base import BaseScraper
from app.scrapers.github_intl_research import GitHubIntlResearchScraper
from app.scrapers.kzoo_summer import KalamazooSummerScraper
from app.scrapers.reufinder import REUFinderIntlScraper


def get_scrapers(db):
    return [
        KalamazooSummerScraper(db),
        REUFinderIntlScraper(db),
        GitHubIntlResearchScraper(db),
    ]
