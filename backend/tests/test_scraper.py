from app.scrapers.base import BaseScraper


class DummyScraper(BaseScraper):
    name = "dummy"
    base_url = "https://example.com"

    def scrape(self):
        return [
            {
                "title": "Test Opportunity",
                "organization": "Test Org",
                "url": "/a",
                "visa_eligibility": "Open to international students",
            }
        ]


class UpdatedDummyScraper(DummyScraper):
    def scrape(self):
        return [
            {
                "title": "Test Opportunity Updated",
                "organization": "Test Org",
                "url": "/a",
            }
        ]


def test_upsert_creates_opportunity(db_session):
    scraper = DummyScraper(db_session)
    results = scraper.run()
    assert len(results) == 1
    opp = results[0]
    assert opp.title == "Test Opportunity"
    assert opp.url == "https://example.com/a"
    assert opp.source == "dummy"
    assert opp.visa_eligibility == "Open to international students"


def test_upsert_updates_existing_by_url(db_session):
    first = DummyScraper(db_session).run()
    second = UpdatedDummyScraper(db_session).run()
    assert len(first) == 1
    assert len(second) == 1
    assert second[0].id == first[0].id
    assert second[0].title == "Test Opportunity Updated"
