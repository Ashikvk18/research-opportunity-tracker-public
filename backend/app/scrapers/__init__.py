from app.scrapers.base import BaseScraper
from app.scrapers.kzoo_summer import KalamazooSummerScraper


def get_scrapers(db):
    return [
        KalamazooSummerScraper(db),
    ]
