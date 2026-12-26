# Research Opportunity Tracker

A web app that tracks real-time research opportunities for computer science students who are international students in the USA.

## Features

- Aggregates research opportunities (REUs, internships, summer research programs)
- Filters by visa eligibility (CPT/OPT/STEM OPT), funding, stipend, deadline, location
- Scheduled web scraping from university and research lab pages
- Manual scraper trigger via API
- Stats summary (total, visa-friendly, with deadlines)
- Detail pages for every opportunity

## Tech Stack

- Frontend: Next.js 14 (App Router) + Tailwind CSS + TypeScript
- Backend: FastAPI (Python 3.13)
- Database: SQLite (dev) / Postgres-compatible via `DATABASE_URL`
- Scraping: httpx + BeautifulSoup/lxml
- Scheduler: APScheduler

## Project Layout

```
backend/
  app/
    main.py            # FastAPI app + lifespan
    config.py          # Settings (env-driven)
    database.py        # SQLAlchemy engine/session
    models.py          # Opportunity model
    schemas.py         # Pydantic schemas
    routers/
      opportunities.py # CRUD + filters + stats
      scrape.py        # Manual scrape trigger
    scrapers/
      base.py          # BaseScraper: fetch → parse → upsert
      kzoo_summer.py   # Kalamazoo College summer opportunities
    scheduler.py       # Periodic scrape jobs
  tests/               # pytest tests
frontend/
  app/                 # Next.js pages
  components/          # Filters, OpportunityCard
  lib/api.ts           # API client
```

## Getting Started

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Open http://localhost:3000

## Testing

```bash
cd backend
python -m pytest tests -q
```

```bash
cd frontend
npm run build
```

## Adding a New Scraper

1. Create a new file in `backend/app/scrapers/` that subclasses `BaseScraper`.
2. Implement `scrape()` returning a list of dicts with at least `title`, `organization`, and `url`.
3. Register it in `backend/app/scrapers/__init__.py` → `get_scrapers()`.

The base class handles fetching, URL normalization, dedup/upsert by URL, and scheduled runs.

## Notes

- Programs marked with `*` on the Kalamazoo College page are treated as open to international students.
- Always respect `robots.txt` and rate limits when adding new sources.

## Code Documentation

Every Python module has a module-level docstring, every public function/method has a docstring, and non-obvious logic has inline comments. Frontend modules use JSDoc/TSDoc comments. File-by-file guide:

| File | Responsibility |
|------|----------------|
| `backend/app/main.py` | FastAPI app factory, CORS, router registration, startup lifespan (creates tables + starts scheduler) |
| `backend/app/config.py` | Environment-driven settings via pydantic-settings |
| `backend/app/database.py` | SQLAlchemy engine, session factory, `get_db` FastAPI dependency |
| `backend/app/models.py` | `Opportunity` SQLAlchemy model — single source of truth for the schema |
| `backend/app/schemas.py` | Pydantic request/response schemas (create/update/read) |
| `backend/app/routers/opportunities.py` | REST endpoints: filtered list, detail, CRUD, stats summary |
| `backend/app/routers/scrape.py` | `POST /scrape/run` manual scrape trigger |
| `backend/app/scrapers/base.py` | `BaseScraper`: fetch → normalize → upsert-by-URL → scheduled run |
| `backend/app/scrapers/kzoo_summer.py` | Parses Kalamazoo College's summer opportunities tables (`*` = intl-friendly) |
| `backend/app/scrapers/reufinder.py` | Parses REU Finder's international-students page (deadlines, citizenship) |
| `backend/app/scrapers/github_intl_research.py` | Parses a curated GitHub README's markdown tables |
| `backend/app/scheduler.py` | APScheduler job that runs all scrapers on an interval |
| `frontend/lib/api.ts` | Typed API client + `Opportunity`/`OpportunityFilters`/`OpportunityStats` types |
| `frontend/components/Filters.tsx` | Filter form (search, type, visa, funding, deadlines, status) |
| `frontend/components/OpportunityCard.tsx` | Card rendering one opportunity |
| `frontend/app/page.tsx` | Main page: stats chips, filters, paginated grid, refresh button |
| `frontend/app/opportunities/[id]/page.tsx` | Server-rendered detail page for one opportunity |
