import logging
from abc import ABC, abstractmethod
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urljoin

import httpx
from bs4 import BeautifulSoup
from sqlalchemy.orm import Session

from app.models import Opportunity

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    name: str = "base"
    base_url: str = ""

    def __init__(self, db: Session):
        self.db = db
        self.client = httpx.Client(
            timeout=30.0,
            follow_redirects=True,
            headers={
                "User-Agent": (
                    "ResearchOpportunityTracker/0.1 "
                    "(+https://github.com/Ashikvk18/research-opportunity-tracker)"
                )
            },
        )

    @abstractmethod
    def scrape(self) -> list[dict[str, Any]]:
        """Return a list of opportunity dictionaries."""

    def fetch(self, url: str) -> str:
        response = self.client.get(url)
        response.raise_for_status()
        return response.text

    def parse(self, html: str) -> BeautifulSoup:
        return BeautifulSoup(html, "lxml")

    def absolute_url(self, url: str) -> str:
        if not url:
            return ""
        return urljoin(self.base_url, url)

    def normalize(self, item: dict[str, Any]) -> dict[str, Any]:
        item = dict(item)
        if "url" in item:
            item["url"] = self.absolute_url(item["url"])
        item.setdefault("source", self.name)
        item.setdefault("status", "new")
        return item

    def upsert(self, item: dict[str, Any]) -> Opportunity:
        url = item.get("url")
        if not url:
            raise ValueError("Opportunity missing url")

        existing = self.db.query(Opportunity).filter(Opportunity.url == url).first()
        if existing:
            for key, value in item.items():
                if value is not None and key != "id":
                    setattr(existing, key, value)
            existing.last_seen = datetime.now(timezone.utc).replace(tzinfo=None)
            self.db.commit()
            self.db.refresh(existing)
            return existing

        opp = Opportunity(**item)
        self.db.add(opp)
        self.db.commit()
        self.db.refresh(opp)
        return opp

    def run(self) -> list[Opportunity]:
        items = self.scrape()
        results = []
        for item in items:
            try:
                normalized = self.normalize(item)
                opp = self.upsert(normalized)
                results.append(opp)
            except Exception:
                logger.exception("Failed to process item from %s: %s", self.name, item)
        return results

    def close(self):
        self.client.close()
