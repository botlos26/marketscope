"""Polymarket Gamma API client."""
import httpx
from typing import Any

GAMMA_BASE = "https://gamma-api.polymarket.com"


async def fetch_markets(limit: int = 50, active: bool = True) -> list[dict[str, Any]]:
    """Fetch top markets from Polymarket Gamma API, sorted by volume."""
    params = {
        "limit": limit,
        "active": str(active).lower(),
        "order": "volume",
        "ascending": "false",
    }
    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.get(f"{GAMMA_BASE}/markets", params=params)
        resp.raise_for_status()
        data = resp.json()

    markets = []
    for m in data:
        markets.append({
            "id": m.get("id"),
            "question": m.get("question", ""),
            "volume": _safe_float(m.get("volume", 0)),
            "outcomePrices": _parse_outcome_prices(m.get("outcomePrices")),
            "endDate": m.get("endDate"),
            "category": _infer_category(m.get("question", ""), m.get("tags", [])),
            "active": m.get("active", True),
            "slug": m.get("slug"),
        })

    return markets


async def search_markets(query: str, limit: int = 20) -> list[dict[str, Any]]:
    """Search markets by keyword."""
    params = {
        "limit": limit,
        "active": "true",
        "_c": query,
    }
    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.get(f"{GAMMA_BASE}/markets", params=params)
        resp.raise_for_status()
        data = resp.json()

    markets = []
    q_lower = query.lower()
    for m in data:
        question = m.get("question", "")
        if q_lower in question.lower():
            markets.append({
                "id": m.get("id"),
                "question": question,
                "volume": _safe_float(m.get("volume", 0)),
                "outcomePrices": _parse_outcome_prices(m.get("outcomePrices")),
                "endDate": m.get("endDate"),
                "category": _infer_category(question, m.get("tags", [])),
                "active": m.get("active", True),
                "slug": m.get("slug"),
            })

    return markets


def _safe_float(val: Any) -> float:
    try:
        return float(val)
    except (TypeError, ValueError):
        return 0.0


def _parse_outcome_prices(raw: Any) -> list[float]:
    """Parse outcomePrices which may be a JSON string or list."""
    if raw is None:
        return []
    if isinstance(raw, list):
        return [_safe_float(p) for p in raw]
    if isinstance(raw, str):
        import json
        try:
            parsed = json.loads(raw)
            return [_safe_float(p) for p in parsed]
        except Exception:
            return []
    return []


def _infer_category(question: str, tags: list) -> str:
    """Infer market category from tags or question text."""
    tag_str = " ".join(str(t).lower() for t in tags)
    q_lower = question.lower()

    if any(w in tag_str or w in q_lower for w in ["weather", "temperature", "rain", "snow", "hurricane"]):
        return "Weather"
    if any(w in tag_str or w in q_lower for w in ["bitcoin", "eth", "crypto", "btc", "solana", "coin"]):
        return "Crypto"
    if any(w in tag_str or w in q_lower for w in ["election", "president", "senate", "congress", "vote", "poll", "trump", "biden"]):
        return "Politics"
    if any(w in tag_str or w in q_lower for w in ["nfl", "nba", "mlb", "nhl", "soccer", "football", "basketball", "baseball", "sport", "game", "match", "championship", "super bowl"]):
        return "Sports"
    return "Other"
