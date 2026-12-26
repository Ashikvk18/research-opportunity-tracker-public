from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class OpportunityBase(BaseModel):
    title: str
    organization: str
    program_type: Optional[str] = None
    pi_or_lab: Optional[str] = None
    location: Optional[str] = None
    deadline: Optional[date] = None
    stipend: Optional[str] = None
    funding: Optional[str] = None
    visa_eligibility: Optional[str] = None
    housing: Optional[str] = None
    description: Optional[str] = None
    url: str
    source: Optional[str] = None
    status: Optional[str] = "new"


class OpportunityCreate(OpportunityBase):
    pass


class OpportunityUpdate(BaseModel):
    title: Optional[str] = None
    organization: Optional[str] = None
    program_type: Optional[str] = None
    pi_or_lab: Optional[str] = None
    location: Optional[str] = None
    deadline: Optional[date] = None
    stipend: Optional[str] = None
    funding: Optional[str] = None
    visa_eligibility: Optional[str] = None
    housing: Optional[str] = None
    description: Optional[str] = None
    url: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None


class OpportunityRead(OpportunityBase):
    id: int
    first_seen: datetime
    last_seen: datetime
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
