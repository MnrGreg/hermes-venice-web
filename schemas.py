VENICE_WEB_SEARCH = {
    "name": "venice_web_search",
    "description": "Search the web via Venice AI (Brave ZDR or Google). Returns clean structured results with titles, URLs, snippets, and dates. Excellent privacy-focused replacement for Hermes web_search.",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Search query (max ~400 chars)"},
            "limit": {"type": "integer", "description": "Number of results (1-20)", "default": 10},
            "search_provider": {
                "type": "string",
                "enum": ["brave", "google"],
                "description": "brave (recommended, zero data retention) or google",
                "default": "brave"
            }
        },
        "required": ["query"]
    }
}

VENICE_WEB_SCRAPE = {
    "name": "venice_web_scrape",
    "description": "Scrape any public URL and return clean Markdown content. Perfect replacement for Hermes web_extract / browse_page. Experimental but high quality.",
    "parameters": {
        "type": "object",
        "properties": {
            "url": {
                "type": "string",
                "description": "Full public URL to scrape (e.g. https://example.com/article)"
            }
        },
        "required": ["url"]
    }
}
