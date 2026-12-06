"""Conservative extraction of information from user-provided public webpages."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from urllib.parse import urlparse
import ipaddress
import socket

import requests
from bs4 import BeautifulSoup

USER_AGENT = "BusinessPlanResearchBot/1.0 (+public-page summarization)"
MAX_BYTES = 1_500_000
TIMEOUT = (4, 8)


@dataclass
class CompetitorResearch:
    url: str
    title: str = ""
    description: str = ""
    headings: list[str] | None = None
    excerpt: str = ""
    status: str = "not fetched"
    error: str = ""

    def to_dict(self):
        return asdict(self)


def _validate_public_url(url: str) -> str:
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("Enter a valid http(s) URL.")
    if parsed.username or parsed.password:
        raise ValueError("URLs containing credentials are not supported.")
    host = parsed.hostname.lower()
    if host in {"localhost"} or host.endswith(".localhost") or host.endswith(".local"):
        raise ValueError("Local network addresses are not supported.")
    try:
        addresses = socket.getaddrinfo(host, parsed.port or (443 if parsed.scheme == "https" else 80))
    except socket.gaierror as exc:
        raise ValueError("The hostname could not be resolved.") from exc
    for item in addresses:
        ip = ipaddress.ip_address(item[4][0])
        if not ip.is_global:
            raise ValueError("Private or non-public network addresses are not supported.")
    return parsed.geturl()


def research_competitor(url: str) -> CompetitorResearch:
    result = CompetitorResearch(url=url.strip(), headings=[])
    try:
        safe_url = _validate_public_url(url)
        response = requests.get(
            safe_url,
            headers={"User-Agent": USER_AGENT, "Accept": "text/html"},
            timeout=TIMEOUT,
            stream=True,
            allow_redirects=False,
        )
        if response.is_redirect:
            result.status = "skipped"
            result.error = "Redirects are not followed. Enter the destination URL directly."
            return result
        response.raise_for_status()
        content_type = response.headers.get("Content-Type", "").lower()
        if "text/html" not in content_type:
            result.status = "skipped"
            result.error = "The URL did not return an HTML page."
            return result
        chunks, total = [], 0
        for chunk in response.iter_content(chunk_size=16_384):
            total += len(chunk)
            if total > MAX_BYTES:
                result.status = "limited"
                result.error = "Page exceeded the 1.5 MB research limit."
                break
            chunks.append(chunk)
        html = b"".join(chunks).decode(response.encoding or "utf-8", errors="replace")
        soup = BeautifulSoup(html, "html.parser")
        for node in soup(["script", "style", "noscript", "svg", "footer", "nav"]):
            node.decompose()
        result.title = soup.title.get_text(" ", strip=True) if soup.title else ""
        meta = soup.find("meta", attrs={"name": "description"})
        result.description = meta.get("content", "").strip()[:500] if meta else ""
        result.headings = [h.get_text(" ", strip=True) for h in soup.find_all(["h1", "h2", "h3"])][:20]
        result.excerpt = " ".join(soup.get_text(" ", strip=True).split())[:6_000]
        if result.status == "not fetched":
            result.status = "success"
    except Exception as exc:
        result.status = "error"
        result.error = str(exc)[:300]
    return result
