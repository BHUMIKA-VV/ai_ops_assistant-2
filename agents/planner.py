import json
import re
from llm.ollama_client import call_llm


PLANNER_PROMPT = """
You are a planning agent.

Convert the user request into a JSON plan.

Available actions:
- search_github(query, limit)
- get_weather(city)

Output ONLY JSON.

Schema:
{
  "steps": [
    {
      "action": "search_github",
      "query": "...",
      "limit": 2
    },
    {
      "action": "get_weather",
      "city": "..."
    }
  ]
}

User request:
"""


def _safe_extract_json(text: str) -> dict | None:
    if not text:
        return None
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        return None
    try:
        return json.loads(match.group())
    except json.JSONDecodeError:
        return None


def _fallback_plan(user_input: str) -> dict:
    """
    Very simple heuristic fallback.
    """
    city = "San Francisco" if "san francisco" in user_input.lower() else "London"

    return {
        "steps": [
            {
                "action": "search_github",
                "query": "ai agent framework",
                "limit": 2
            },
            {
                "action": "get_weather",
                "city": city
            }
        ],
        "planner_note": "LLM planner timed out, heuristic fallback used"
    }


def plan_task(user_input: str) -> dict:
    response = call_llm(PLANNER_PROMPT + user_input, timeout=15)
    parsed = _safe_extract_json(response)

    if not parsed:
        return _fallback_plan(user_input)

    return parsed
