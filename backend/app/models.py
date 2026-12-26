from sqlalchemy import Column, Integer, String, Text, Date, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Opportunity(Base):
    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    organization = Column(String, nullable=False)
    program_type = Column(String, nullable=True)
    pi_or_lab = Column(String, nullable=True)
    location = Column(String, nullable=True)
    deadline = Column(Date, nullable=True)
    stipend = Column(String, nullable=True)
    funding = Column(String, nullable=True)
    visa_eligibility = Column(Text, nullable=True)
    housing = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    url = Column(String, unique=True, index=True, nullable=False)
    source = Column(String, nullable=True)
    status = Column(String, default="new")
    first_seen = Column(DateTime, server_default=func.now())
    last_seen = Column(DateTime, server_default=func.now(), onupdate=func.now())
    raw_html = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
