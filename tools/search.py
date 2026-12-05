from tavily import TavilyClient
from config import TAVILY_API_KEY

def web_search(query, max_result=5):
    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is missing.")
    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")
    if not 1 <= max_result <= 10:
        raise ValueError("max_result must be between in 1 to 10.")
    client = TavilyClient(api_key=TAVILY_API_KEY)
    try:
        response = client.search(
            query=query, search_depth='basic', max_results=max_result
        )
        results = []
        for item in response.get("results", []):
            results.append({
                "title": item.get("title",""),
                "url": item.get("url",""),
                "content": item.get("content",""),
                "score": item.get("score")
            })
        return results
    except Exception as error:
        raise RuntimeError(f"Web search failed :{error}")from error
