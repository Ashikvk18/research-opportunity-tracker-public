"""Scraper for Kalamazoo College's computer science summer opportunities page."""

import re
from typing import Any
from urllib.parse import urljoin

from app.scrapers.base import BaseScraper


class KalamazooSummerScraper(BaseScraper):
    """Scrapes Kalamazoo College's CS summer opportunities page.

    The page marks programs open to international students with an asterisk.
    """

    name = "kalamazoo_summer"
    base_url = "https://computerscience.kzoo.edu/summer/"

    def scrape(self) -> list[dict[str, Any]]:
        """Parse every table cell that contains a link into an opportunity."""
        html = self.fetch(self.base_url)
        soup = self.parse(html)
        opportunities = []

        for table in soup.find_all("table"):
            for row in table.find_all("tr"):
                for cell in row.find_all("td"):
                    link = cell.find("a", href=True)
                    if not link:
                        continue

                    cell_text = cell.get_text(" ", strip=True)
                    if "Opportunities from" in cell_text:
                        continue

                    title = link.get_text(" ", strip=True).rstrip("*").strip()
                    if not title:
                        continue

                    description = cell_text

                    # Try to recover the institution name from the text around
                    # the link. If what remains looks like a description
                    # (long, lowercase, or containing program keywords) rather
                    # than an org name, fall back to the link text itself.
                    remainder = cell_text.replace(title, "", 1)
                    remainder = remainder.strip(" –-*")
                    remainder = re.split(r"[.!?]", remainder)[0].strip(" –-*")

                    descriptive_words = (
                        "summer",
                        "research",
                        "internship",
                        "program",
                        "opportunity",
                        "experience",
                    )
                    looks_descriptive = (
                        not remainder
                        or len(remainder) > 60
                        or remainder[0].islower()
                        or any(word in remainder.lower() for word in descriptive_words)
                    )
                    organization = title if looks_descriptive else remainder
                    if len(organization) > 120:
                        organization = organization[:117] + "..."

                    # The page marks international-friendly programs with "*".
                    visa = (
                        "Open to international students"
                        if "*" in cell_text
                        else "Check program website"
                    )

                    opportunities.append(
                        {
                            "title": title,
                            "organization": organization,
                            "program_type": "Summer Research/REU",
                            "visa_eligibility": visa,
                            "description": description,
                            "url": urljoin(self.base_url, link["href"]),
                            "source": self.name,
                            "raw_html": cell.prettify(),
                        }
                    )

        # A single program can appear in multiple table cells; dedupe by URL.
        seen = set()
        unique = []
        for opp in opportunities:
            if opp["url"] not in seen:
                seen.add(opp["url"])
                unique.append(opp)
        return unique
