from __future__ import annotations

from typing import Optional

try:
    import urllib.request
    import json as _json
except ImportError:  # pragma: no cover - stdlib always present
    urllib = None  # type: ignore[assignment]


def rewrite_description(
    description: str,
    platform: str,
    audience_hint: str = "",
    base_url: str = "http://localhost:11434",
    model: str = "llama3.2",
    timeout: float = 10.0,
) -> Optional[str]:
    """Optional: rewrite a description using an OpenAI-compatible endpoint (default Ollama).

    Returns the rewritten description, or None if the request fails or
    urllib is unavailable.  Network is never required for basic CLI use.
    """
    if urllib is None:
        return None

    prompt = (
        f"Rewrite this item description for {platform} shoppers."
    )
    if audience_hint:
        prompt += f" Audience: {audience_hint}."
    prompt += f" Keep it under 400 words, plain English, no fluff:\n\n{description}"

    payload = _json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            data = _json.loads(body)
            return data.get("response", "").strip() or None
    except Exception:
        return None
