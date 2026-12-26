# Research Opportunity Tracker

A web app that tracks real-time research opportunities for computer science students who are international students in the USA.

## Features

- Aggregates research opportunities (REUs, internships, PhD RA positions, summer research programs)
- Filters by visa eligibility (CPT/OPT/STEM OPT), funding, stipend, deadline, location
- Scheduled web scraping from university and research lab pages
- Manual curation and editing of opportunity details

## Tech Stack

- Frontend: Next.js (App Router) + Tailwind CSS
- Backend: FastAPI (Python)
- Database: SQLite (dev) / Postgres (prod)
- Scraping: httpx + selectolax/BeautifulSoup, Playwright for JS-heavy pages

## Getting Started

See `backend/README.md` and `frontend/README.md` for setup instructions.
