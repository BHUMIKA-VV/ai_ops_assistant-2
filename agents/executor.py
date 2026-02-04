from tools.github_tool import search_github
from tools.weather_tool import get_weather


def execute_plan(plan: dict) -> dict:
    results = {}

    for step in plan.get("steps", []):
        action = step.get("action")

        try:
            if action == "search_github":
                results["repositories"] = search_github(
                    query=step["query"],
                    limit=step.get("limit", 2)
                )

            elif action == "get_weather":
                results["weather"] = get_weather(step["city"])

        except Exception as e:
            # Graceful failure instead of 500
            results[action] = {
                "error": str(e),
                "status": "failed"
            }

    return results
