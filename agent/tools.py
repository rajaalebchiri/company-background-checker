import os
from typing import Any, Callable, List, cast
from langchain_tavily import TavilySearch
from newsapi import NewsApiClient

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

async def search(search_query: str) -> str:
    """Search for the requested search_query.

    This function performs a search using the Tavily search engine, which is designed
    to provide comprehensive, accurate, and trusted results.
    It's particularly useful for answering questions about current events.
    """

    wrapped = TavilySearch(max_results=5, topic="general")
    return cast(dict[str, Any], await wrapped.ainvoke({"query": search_query}))


async def get_news(query: str, sources: str, category: str) -> str:
    """Get the latest news of the requested query.

    Args:
        query: name of the company
        sources: list of trusted sources (e.g. bbc, source 1, ....)
        category: the category. Possible options: business, entertainment, general, health, science, sports, technology.

    This function performs a search using the new api.
    It's particularly useful for getting latest news about the provided query.
    """

    print("query", query)
    print("category", category)
    print("sources", sources)

    newsapi = NewsApiClient(api_key=NEWS_API_KEY)

    # /v2/top-headlines
    top_headlines = newsapi.get_top_headlines(q=query, sources=sources, language="en")

    return top_headlines


TOOLS: List[Callable[..., Any]] = [search, get_news]
