"""SQLAlchemy models.

`Opportunity` is the single source of truth for what the app stores. Every
scraped or manually-entered listing becomes one row in this table.
"""

from sqlalchemy import Column, Integer, String, Text, Date, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Opportunity(Base):
    """A single research opportunity listing.

    `url` is unique and is the deduplication key used by scrapers: re-scraping
    the same URL updates the existing row instead of creating a duplicate.
    """

    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True, index=True)

    # Core descriptive fields
    title = Column(String, nullable=False)
    organization = Column(String, nullable=False)
    program_type = Column(String, nullable=True)  # e.g. "REU", "Mentorship/Fellowship"
    pi_or_lab = Column(String, nullable=True)
    location = Column(String, nullable=True)
    description = Column(Text, nullable=True)

    # Logistics / eligibility fields used by the UI filters
    deadline = Column(Date, nullable=True)
    stipend = Column(String, nullable=True)
    funding = Column(String, nullable=True)
    visa_eligibility = Column(Text, nullable=True)  # free-text notes about CPT/OPT/etc.
    housing = Column(String, nullable=True)

    # Identity / provenance fields
    url = Column(String, unique=True, index=True, nullable=False)
    source = Column(String, nullable=True)  # scraper name, e.g. "kalamazoo_summer"
    status = Column(String, default="new")  # new | updated | closed
    raw_html = Column(Text, nullable=True)  # original snippet for re-parsing

    # Timestamps
    first_seen = Column(DateTime, server_default=func.now())
    last_seen = Column(DateTime, server_default=func.now(), onupdate=func.now())
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
