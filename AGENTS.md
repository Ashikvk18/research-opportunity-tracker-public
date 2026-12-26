# Agent Notes

## Commands

- Backend install: `cd backend && python -m venv venv && venv\Scripts\python.exe -m pip install -r requirements.txt`
- Backend run: `cd backend && venv\Scripts\python.exe -m uvicorn app.main:app --reload`
- Backend test: `cd backend && venv\Scripts\python.exe -m pytest tests -q`
- Frontend install: `cd frontend && npm install`
- Frontend dev: `cd frontend && npm run dev`
- Frontend build: `cd frontend && npm run build`

## Conventions

- Commit granularity: one logical change per commit; author is the repo owner only (no co-author trailers).
- Scrapers live in `backend/app/scrapers/` and must subclass `BaseScraper`; register new scrapers in `get_scrapers()`.
- DB is SQLite at `backend/data/research.db` by default; override with `DATABASE_URL`.
