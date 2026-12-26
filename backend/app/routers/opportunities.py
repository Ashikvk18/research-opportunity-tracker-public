"""REST endpoints for browsing, filtering, and managing opportunities."""

from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, nullslast
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Opportunity
from app.schemas import OpportunityCreate, OpportunityRead, OpportunityUpdate

router = APIRouter(prefix="/opportunities", tags=["opportunities"])


@router.get("/", response_model=list[OpportunityRead])
def list_opportunities(
    db: Session = Depends(get_db),
    program_type: Optional[str] = Query(None),
    visa_friendly: Optional[bool] = Query(None),
    funding: Optional[str] = Query(None),
    deadline_before: Optional[date] = Query(None),
    deadline_after: Optional[date] = Query(None),
    search: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    include_expired: bool = Query(False),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
):
    """List opportunities with optional filters.

    `visa_friendly` uses a keyword heuristic on `visa_eligibility`
    (international / CPT / OPT) since eligibility is free text.
    Listings with a deadline in the past are hidden unless
    `include_expired=true`.
    Results are ordered by soonest deadline first (nulls last), then newest.
    """
    query = db.query(Opportunity)

    if program_type:
        query = query.filter(Opportunity.program_type.ilike(f"%{program_type}%"))
    if visa_friendly is not None:
        visa_filter = (
            Opportunity.visa_eligibility.ilike("%international%")
            | Opportunity.visa_eligibility.ilike("%CPT%")
            | Opportunity.visa_eligibility.ilike("%OPT%")
        )
        if visa_friendly:
            query = query.filter(visa_filter)
        else:
            query = query.filter(~visa_filter)
    if funding:
        query = query.filter(Opportunity.funding.ilike(f"%{funding}%"))
    if deadline_before:
        query = query.filter(Opportunity.deadline <= deadline_before)
    if deadline_after:
        query = query.filter(Opportunity.deadline >= deadline_after)
    if search:
        query = query.filter(
            Opportunity.title.ilike(f"%{search}%")
            | Opportunity.organization.ilike(f"%{search}%")
            | Opportunity.pi_or_lab.ilike(f"%{search}%")
        )
    if status:
        query = query.filter(Opportunity.status == status)
    if not include_expired:
        # Hide listings whose deadline has already passed; null deadlines
        # (unknown/TBD) are always shown.
        today = date.today()
        query = query.filter(
            (Opportunity.deadline.is_(None)) | (Opportunity.deadline >= today)
        )

    query = query.order_by(nullslast(Opportunity.deadline.asc()), Opportunity.created_at.desc())
    return query.offset(skip).limit(limit).all()


@router.get("/stats/summary")
def summary(db: Session = Depends(get_db)):
    """Aggregate counts shown as chips on the frontend (total/visa/deadline)."""
    total = db.query(func.count(Opportunity.id)).scalar() or 0
    visa_filter = (
        Opportunity.visa_eligibility.ilike("%international%")
        | Opportunity.visa_eligibility.ilike("%CPT%")
        | Opportunity.visa_eligibility.ilike("%OPT%")
    )
    visa_friendly = db.query(func.count(Opportunity.id)).filter(visa_filter).scalar() or 0
    with_deadline = (
        db.query(func.count(Opportunity.id)).filter(Opportunity.deadline.isnot(None)).scalar() or 0
    )
    expired = (
        db.query(func.count(Opportunity.id))
        .filter(Opportunity.deadline < date.today())
        .scalar()
        or 0
    )
    return {
        "total": total,
        "visa_friendly": visa_friendly,
        "with_deadline": with_deadline,
        "expired": expired,
    }


@router.get("/{opportunity_id}", response_model=OpportunityRead)
def get_opportunity(opportunity_id: int, db: Session = Depends(get_db)):
    """Fetch a single opportunity by primary key."""
    opp = db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
    if not opp:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    return opp


@router.post("/", response_model=OpportunityRead, status_code=201)
def create_opportunity(opportunity: OpportunityCreate, db: Session = Depends(get_db)):
    """Manually add an opportunity; rejects duplicate URLs."""
    existing = db.query(Opportunity).filter(Opportunity.url == opportunity.url).first()
    if existing:
        raise HTTPException(status_code=400, detail="Opportunity with this URL already exists")
    db_opp = Opportunity(**opportunity.model_dump())
    db.add(db_opp)
    db.commit()
    db.refresh(db_opp)
    return db_opp


@router.patch("/{opportunity_id}", response_model=OpportunityRead)
def update_opportunity(opportunity_id: int, opportunity: OpportunityUpdate, db: Session = Depends(get_db)):
    """Partially update an opportunity; only provided fields are changed."""
    db_opp = db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
    if not db_opp:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    for field, value in opportunity.model_dump(exclude_unset=True).items():
        setattr(db_opp, field, value)
    db.commit()
    db.refresh(db_opp)
    return db_opp


@router.delete("/{opportunity_id}", status_code=204)
def delete_opportunity(opportunity_id: int, db: Session = Depends(get_db)):
    """Delete an opportunity by primary key."""
    db_opp = db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
    if not db_opp:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    db.delete(db_opp)
    db.commit()
