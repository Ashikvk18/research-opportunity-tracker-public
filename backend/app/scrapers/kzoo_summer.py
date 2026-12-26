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

                    org_text = cell_text.replace(title, "", 1).strip(" –-")
                    org_text = re.split(r"[.!?]", org_text)[0].strip()
                    if len(org_text) > 120:
                        org_text = org_text[:117] + "..."
                    organization = org_text or title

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
                            "url": urljoin(self.base_url, link["href"]),
                            "source": self.name,
                            "raw_html": cell.prettify(),
                        }
                    )

        seen = set()
        unique = []
        for opp in opportunities:
            if opp["url"] not in seen:
                seen.add(opp["url"])
                unique.append(opp)
        return unique
