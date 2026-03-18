from duckduckgo_search import DDGS
import logging

logger = logging.getLogger(__name__)

def search_sector_data(sector: str) -> str:
    queries = [
        f"{sector} sector India trade opportunities 2025",
        f"{sector} India export import market trends",
        f"{sector} India market growth news",
    ]

    all_results = []

    with DDGS() as ddgs:
        for query in queries:
            try:
                results = ddgs.text(query, max_results=4)
                for r in results:
                    all_results.append(f"Title: {r['title']}\nSummary: {r['body']}\nSource: {r['href']}\n")
            except Exception as e:
                logger.warning(f"Search failed for query '{query}': {e}")
                continue

    if not all_results:
        return f"No search results found for {sector}. Using general knowledge for analysis."

    return "\n---\n".join(all_results)