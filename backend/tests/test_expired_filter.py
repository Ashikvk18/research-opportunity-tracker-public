from datetime import date, timedelta

from app.models import Opportunity
from app.routers.opportunities import list_opportunities


def _make(db, url, deadline):
    opp = Opportunity(title=url, organization="Org", url=url, deadline=deadline)
    db.add(opp)
    db.commit()
    return opp


def _list(db, include_expired):
    return list_opportunities(
        db=db,
        program_type=None,
        visa_friendly=None,
        funding=None,
        deadline_before=None,
        deadline_after=None,
        search=None,
        status=None,
        include_expired=include_expired,
        skip=0,
        limit=100,
    )


def test_expired_hidden_by_default(db_session):
    today = date.today()
    _make(db_session, "https://x/expired", today - timedelta(days=1))
    _make(db_session, "https://x/future", today + timedelta(days=1))
    _make(db_session, "https://x/none", None)

    urls = {o.url for o in _list(db_session, include_expired=False)}
    assert "https://x/expired" not in urls
    assert "https://x/future" in urls
    assert "https://x/none" in urls


def test_include_expired_returns_past_deadlines(db_session):
    today = date.today()
    _make(db_session, "https://x/expired", today - timedelta(days=1))

    urls = {o.url for o in _list(db_session, include_expired=True)}
    assert "https://x/expired" in urls
