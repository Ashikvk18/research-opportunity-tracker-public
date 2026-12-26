import re
from datetime import datetime
from typing import Any, Optional

from app.scrapers.base import BaseScraper

RAW_URL = (
    "https://raw.githubusercontent.com/"
    "smsnobin77/Academic-research-opportunities-for-international-students/"
    "main/README.md"
)

MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)


class GitHubIntlResearchScraper(BaseScraper):
    """Scrapes a curated GitHub README of research programs for international students."""

    name = "github_intl_research"
    base_url = RAW_URL

    def scrape(self) -> list[dict[str, Any]]:
        text = self.fetch(self.base_url)
        opportunities = []
        region = None
        in_programs = False

        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("## ") and not stripped.startswith("### "):
                in_programs = stripped.startswith("## Mentorship Programs")
                region = None
                continue
            if not in_programs:
                continue
            if stripped.startswith("### "):
                region = stripped.lstrip("#").strip()
                continue
            if not stripped.startswith("|"):
                continue

            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) < 3:
                continue
            if "Program Name" in cells[0] or set(cells[0]) <= {"-", ":", " "}:
                continue

            opp = self._parse_row(cells, region)
            if opp:
                opportunities.append(opp)
        return opportunities

    def _parse_row(self, cells: list[str], region: Optional[str]) -> Optional[dict[str, Any]]:
        name_cell, deadline_cell, comment_cell = cells[0], cells[1], cells[2]

        link_match = re.search(r"\[([^\]]+)\]\(([^)]+)\)", name_cell)
        url = link_match.group(2) if link_match else None
        if not url:
            comment_link = re.search(r"\[([^\]]+)\]\(([^)]+)\)", comment_cell)
            if comment_link:
                url = comment_link.group(2)
        if not url:
            return None

        title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", name_cell)
        title = re.sub(r"\s+", " ", title).strip(" *")
        title = re.sub(r"\s+Link$", "", title).strip()
        if not title:
            return None

        comment = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", comment_cell)
        comment = re.sub(r"\s+", " ", comment).strip()

        deadline = self._parse_deadline(deadline_cell)
        location = region or "Various"

        return {
            "title": title,
            "organization": region or "Various institutions",
            "program_type": "Mentorship/Fellowship",
            "location": location,
            "deadline": deadline,
            "visa_eligibility": "Open to international students",
            "description": comment,
            "url": url,
            "source": self.name,
        }

    def _parse_deadline(self, cell: str):
        match = re.search(
            r"(" + "|".join(MONTHS) + r")\s+\d{1,2},?\s+\d{4}",
            cell,
            re.IGNORECASE,
        )
        if not match:
            return None
        for fmt in ("%B %d, %Y", "%B %d %Y"):
            try:
                return datetime.strptime(match.group(0), fmt).date()
            except ValueError:
                continue
        return None
