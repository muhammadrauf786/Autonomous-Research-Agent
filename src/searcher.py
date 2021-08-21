"""
Day 042 - Autonomous Research Agent
src/searcher.py

Wraps DuckDuckGo Search API to fetch high-quality URLs based on research prompts.
"""

from typing import List
from duckduckgo_search import DDGS

def get_search_results(query: str, max_results: int = 5) -> List[str]:
    """Queries DuckDuckGo search for relevant links."""
    urls = []
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=max_results)
            for r in results:
                href = r.get("href")
                if href:
                    urls.append(href)
    except Exception as e:
        print(f"⚠️ Search failed: {e}. Falling back to mock references.")
        # Mock fallback links
        urls = [
            "https://en.wikipedia.org/wiki/Solid-state_battery",
            "https://www.nature.com/articles/s41560-023-01300-3",
            "https://www.sciencedirect.com/topics/engineering/solid-state-batteries"
        ]
        
    return urls[:max_results]
