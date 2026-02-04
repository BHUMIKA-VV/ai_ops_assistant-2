import json
import re
from llm.ollama_client import call_llm


VERIFIER_PROMPT = """
You are a verification agent.

Check whether the result satisfies the user request.
Respond ONLY with JSON:
{ "verified": true } or { "verified": false }

User request:
{task}

Result:
{result}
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


def verify(task: str, result: dict) -> dict:
    try:
        response = call_llm(
            VERIFIER_PROMPT.format(
                task=task,
                result=json.dumps(result)
            ),
            timeout=15
        )

        parsed = _safe_extract_json(response)

        # If verifier fails → keep result, mark unverified
        if not parsed or not isinstance(parsed, dict):
            result["verified"] = False
            result["verifier_note"] = "Verifier skipped (timeout or invalid output)"
            return result

        # ✅ SAFE: only read key if it exists
        result["verified"] = bool(parsed.get("verified", False))
        return result

    except Exception as e:
        # Absolute safety: verifier can never crash
        result["verified"] = False
        result["verifier_error"] = str(e)
        return result
