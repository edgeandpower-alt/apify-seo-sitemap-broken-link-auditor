from __future__ import annotations
import asyncio
import time
from urllib.parse import urljoin
import requests
from apify import Actor
from bs4 import BeautifulSoup


async def main() -> None:
    async with Actor:
        actor_input = await Actor.get_input() or {}
        urls = actor_input.get("startUrls") or ["https://example.com"]
        max_links = int(actor_input.get("maxLinksPerPage", 25))
        headers = {"User-Agent": "SmartCalcSEOAuditorBot/1.0"}

        for raw_url in urls:
            url = raw_url["url"] if isinstance(raw_url, dict) else str(raw_url)
            t0 = time.perf_counter()
            try:
                r = requests.get(url, headers=headers, timeout=15)
                ms = round((time.perf_counter() - t0) * 1000, 1)
                soup = BeautifulSoup(r.text, "html.parser")
                title = (soup.title.string or "").strip() if soup.title else ""
                desc_tag = soup.find("meta", attrs={"name": "description"})
                meta_desc = (desc_tag.get("content") or "").strip() if desc_tag else ""
                canon_tag = soup.find("link", attrs={"rel": "canonical"})
                canonical = (canon_tag.get("href") or "").strip() if canon_tag else ""
                json_ld_count = len(soup.find_all("script", attrs={"type": "application/ld+json"}))

                broken_links = []
                checked = 0
                for a in soup.find_all("a", href=True):
                    href = urljoin(url, a["href"])
                    if not href.startswith(("http://", "https://")):
                        continue
                    checked += 1
                    if checked > max_links:
                        break
                    try:
                        lr = requests.head(href, headers=headers, allow_redirects=True, timeout=8)
                        if lr.status_code >= 400:
                            broken_links.append({"link": href, "status": lr.status_code})
                    except Exception:
                        broken_links.append({"link": href, "status": "unreachable"})

                await Actor.push_data({
                    "url": url,
                    "http_status": r.status_code,
                    "response_ms": ms,
                    "title": title,
                    "title_length": len(title),
                    "meta_description_length": len(meta_desc),
                    "canonical_url": canonical,
                    "json_ld_schemas_found": json_ld_count,
                    "links_checked": checked,
                    "broken_links_count": len(broken_links),
                    "broken_links": broken_links,
                    "seo_health_score": max(0, 100 - (0 if title else 25) - (0 if meta_desc else 20) - (len(broken_links) * 10)),
                })
            except Exception as exc:
                await Actor.push_data({"url": url, "error": str(exc), "seo_health_score": 0})


if __name__ == "__main__":
    asyncio.run(main())
