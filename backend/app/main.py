"""FastAPI application entrypoint.

Wires together the database engine, routers, CORS middleware, and the
scraping scheduler. The app lifespan creates tables on startup and starts
the periodic scrape job.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app.routers import opportunities, scrape
from app.scheduler import start_scheduler

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables and start the scrape scheduler on startup."""
    Base.metadata.create_all(bind=engine)
    start_scheduler()
    yield


app = FastAPI(title="Research Opportunity Tracker", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(opportunities.router)
app.include_router(scrape.router)


@app.get("/health")
def health():
    """Liveness probe used by monitors and the CI smoke checks."""
    return {"status": "ok"}
