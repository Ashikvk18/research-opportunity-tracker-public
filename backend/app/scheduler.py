import logging
from datetime import datetime, timezone

from apscheduler.schedulers.background import BackgroundScheduler

from app.config import settings
from app.database import SessionLocal
from app.scrapers import get_scrapers

logger = logging.getLogger(__name__)
scheduler = BackgroundScheduler()


def run_scrapers():
    db = SessionLocal()
    try:
        for scraper in get_scrapers(db):
            try:
                logger.info("Running scraper: %s", scraper.name)
                results = scraper.run()
                logger.info("Scraper %s produced %d opportunities", scraper.name, len(results))
            except Exception:
                logger.exception("Scraper %s failed", scraper.name)
            finally:
                scraper.close()
    finally:
        db.close()


def start_scheduler():
    scheduler.add_job(
        run_scrapers,
        "interval",
        hours=settings.scrape_interval_hours,
        id="scrape_opportunities",
        replace_existing=True,
        next_run_time=datetime.now(timezone.utc),
    )
    scheduler.start()
    logger.info("Scheduler started with interval %s hours", settings.scrape_interval_hours)
