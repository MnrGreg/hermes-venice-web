import json
import os
import requests

def venice_web_search(args: dict, **kwargs) -> str:
    query = args.get("query", "").strip()
    if not query:
        return json.dumps({"error": "query is required"})

    limit = min(max(int(args.get("limit", 10)), 1), 20)
    provider = args.get("search_provider", "brave")

    api_key = os.getenv("VENICE_API_KEY")
    if not api_key:
        return json.dumps({"error": "VENICE_API_KEY not set"})

    try:
        resp = requests.post(
            "https://api.venice.ai/api/v1/augment/search",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"query": query, "limit": limit, "search_provider": provider},
            timeout=20
        )
        resp.raise_for_status()
        data = resp.json()

        return json.dumps({
            "query": data.get("query"),
            "results": data.get("results", []),
            "provider": provider,
            "count": len(data.get("results", []))
        })
    except Exception as e:
        return json.dumps({"error": f"Search failed: {str(e)}"})


def venice_web_scrape(args: dict, **kwargs) -> str:
    url = args.get("url", "").strip()
    if not url.startswith("http"):
        return json.dumps({"error": "Valid http/https URL required"})

    api_key = os.getenv("VENICE_API_KEY")
    if not api_key:
        return json.dumps({"error": "VENICE_API_KEY not set"})

    try:
        resp = requests.post(
            "https://api.venice.ai/api/v1/augment/scrape",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"url": url},
            timeout=30
        )
        resp.raise_for_status()
        data = resp.json()

        return json.dumps({
            "url": data.get("url"),
            "content": data.get("content", ""),
            "format": data.get("format", "markdown"),
            "length": len(data.get("content", ""))
        })
    except Exception as e:
        return json.dumps({"error": f"Scrape failed: {str(e)}"})
