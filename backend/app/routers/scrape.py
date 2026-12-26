"""Manual scrape-trigger endpoint."""

import logging

from fastapi import APIRouter

from app.database import SessionLocal
from app.scrapers import get_scrapers

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/scrape", tags=["scrape"])


@router.post("/run")
def run_scrapers_now():
    """Run every registered scraper once, synchronously.

    Returns a mapping of scraper name -> number of opportunities upserted
    (or an error string if that scraper failed).
    """
    db = SessionLocal()
    results = {}
    try:
        for scraper in get_scrapers(db):
            try:
                opportunities = scraper.run()
                results[scraper.name] = len(opportunities)
            except Exception as exc:
                logger.exception("Scraper %s failed", scraper.name)
                results[scraper.name] = f"error: {exc}"
            finally:
                scraper.close()
    finally:
        db.close()
    return results
