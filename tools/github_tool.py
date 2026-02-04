import os
import requests

GITHUB_API = "https://api.github.com/search/repositories"
TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json"
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def search_github(query: str, limit: int = 2) -> list:
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": limit
    }

    try:
        response = requests.get(
            GITHUB_API,
            headers=HEADERS,
            params=params,
            timeout=15
        )
        response.raise_for_status()

        items = response.json().get("items", [])
        results = []

        for repo in items:
            results.append({
                "name": repo.get("full_name"),
                "description": repo.get("description"),
                "stars": repo.get("stargazers_count"),
                "url": repo.get("html_url")
            })

        return results

    except requests.RequestException as e:
        # ✅ Graceful GitHub failure
        return [
            {
                "error": "GitHub API request failed",
                "details": str(e)
            }
        ]
