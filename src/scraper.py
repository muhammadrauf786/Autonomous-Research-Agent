"""
Day 042 - Autonomous Research Agent
src/scraper.py

Asynchronously scrapes text content from multiple URLs concurrently using aiohttp and bs4.
"""

import aiohttp
import asyncio
from bs4 import BeautifulSoup
from typing import List, Dict

async def scrape_single_url(session: aiohttp.ClientSession, url: str) -> Dict[str, str]:
    """Scrapes a single URL and strips scripts/styles to return clean text."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
    }
    
    try:
        async with session.get(url, headers=headers, timeout=10) as response:
            if response.status != 200:
                return {"url": url, "text": ""}
                
            html = await response.text()
            soup = BeautifulSoup(html, "html.parser")
            
            # Decompose heavy formatting tags
            for s in soup(["script", "style", "nav", "footer", "header", "svg", "iframe"]):
                s.decompose()
                
            body_text = soup.get_text(separator=" ").strip()
            # Collapse spaces
            import re
            body_text = re.sub(r"\s+", " ", body_text)
            
            return {"url": url, "text": body_text}
    except Exception as e:
        # Gracefully swallow errors (HTTP 403, timeouts) to continue pipeline
        return {"url": url, "text": ""}

async def scrape_urls_concurrently(urls: List[str]) -> List[Dict[str, str]]:
    """Runs aiohttp requests concurrently across the provided URLs."""
    async with aiohttp.ClientSession() as session:
        tasks = [scrape_single_url(session, url) for url in urls]
        return await asyncio.gather(*tasks)
