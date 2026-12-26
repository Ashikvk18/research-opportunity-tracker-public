"""Scraper for REU Finder's international-students opportunities page."""

import re
from datetime import datetime
from typing import Any, Optional
from urllib.parse import urljoin

from app.scrapers.base import BaseScraper


class REUFinderIntlScraper(BaseScraper):
    """Scrapes REU Finder's page of programs open to international students."""

    name = "reufinder_international"
    base_url = "https://reufinder.com/programs-for-international-students-daca-undocumented-students/"

    LABELS = (
        "Levels:",
        "Minimum GPA:",
        "Citizenship Requirements:",
        "Deadline to Apply:",
        "Apply",
    )

    def scrape(self) -> list[dict[str, Any]]:
        """Split the page content on <hr> tags — each block is one program."""
        html = self.fetch(self.base_url)
        soup = self.parse(html)
        content = soup.find("div", class_="entry-content") or soup.body

        # Programs are separated by horizontal rules; group sibling nodes
        # between consecutive <hr> elements into blocks.
        blocks: list[list[Any]] = []
        current: list[Any] = []
        for el in content.children:
            if getattr(el, "name", None) == "hr":
                if current:
                    blocks.append(current)
                    current = []
            else:
                current.append(el)
        if current:
            blocks.append(current)

        opportunities = []
        seen_titles = set()
        for block in blocks:
            opp = self._parse_block(block)
            if not opp:
                continue
            # The same program can be listed under multiple categories;
            # dedupe within this scrape by normalized title.
            key = opp["title"].lower()
            if key in seen_titles:
                continue
            seen_titles.add(key)
            opportunities.append(opp)
        return opportunities

    def _parse_block(self, block: list[Any]) -> Optional[dict[str, Any]]:
        """Extract title, apply URL, citizenship, and deadline from one block."""
        from bs4 import BeautifulSoup

        block_html = "".join(str(el) for el in block)
        frag = BeautifulSoup(block_html, "lxml")
        text = frag.get_text(" ", strip=True)
        text = re.sub(r"\s+", " ", text)
        if len(text) < 80:
            return None

        # Title heuristic: first <strong>/<b> that is not a metadata label
        # (deadline/citizenship/etc.) and not inside the metadata paragraph.
        bad_keywords = ("deadline", "citizenship", "levels:", "minimum gpa", "apply")
        title = ""
        for tag in frag.find_all(["strong", "b"]):
            candidate = re.sub(r"\s+", " ", tag.get_text(" ", strip=True)).strip(" *")
            if not (5 <= len(candidate) <= 140):
                continue
            if any(keyword in candidate.lower() for keyword in bad_keywords):
                continue
            parent_p = tag.find_parent("p")
            if parent_p:
                parent_text = parent_p.get_text(" ", strip=True)
                if "Deadline to Apply" in parent_text or "Citizenship Requirements" in parent_text:
                    continue
            title = candidate
            break
        if not title:
            first_p = frag.find("p")
            if first_p:
                title = first_p.get_text(" ", strip=True)[:140]
        if not title:
            return None

        apply_url = None
        for a in frag.find_all("a", href=True):
            if "apply" in a.get_text(" ", strip=True).lower():
                apply_url = urljoin(self.base_url, a["href"])
                break
        if not apply_url:
            return None

        citizenship = self._extract(text, "Citizenship Requirements")
        deadline_text = self._extract(text, "Deadline to Apply")
        deadline = self._parse_deadline(deadline_text)

        visa = citizenship or "International students"
        description = text[:2000]

        return {
            "title": title,
            "organization": title,
            "program_type": "REU/Research",
            "deadline": deadline,
            "visa_eligibility": visa,
            "description": description,
            "url": apply_url,
            "source": self.name,
            "raw_html": block_html[:5000],
        }

    def _extract(self, text: str, label: str) -> Optional[str]:
        """Pull the value after `label` up to the next known label or EOS."""
        lookahead = "|".join(re.escape(l) for l in self.LABELS if l != label)
        pattern = re.escape(label) + r"\s*[:\-–]?\s*(.*?)(?=(?:" + lookahead + r")|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if not match:
            return None
        value = re.sub(r"\s+", " ", match.group(1)).strip(" .")
        return value or None

    def _parse_deadline(self, text: Optional[str]):
        """Best-effort parse of 'Month DD, YYYY' deadline strings to a date."""
        if not text:
            return None
        for fmt in ("%B %d, %Y", "%b %d, %Y", "%B %d %Y", "%b %d %Y"):
            try:
                return datetime.strptime(text.strip(), fmt).date()
            except ValueError:
                continue
        return None
