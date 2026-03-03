"""Kalshi API client — public endpoints only (no auth for demo data)."""
import httpx
from typing import Any

KALSHI_BASE = "https://api.elections.kalshi.com/trade-api/v2"


async def fetch_weather_markets(limit: int = 50) -> list[dict[str, Any]]:
    """
    Fetch active weather-related markets from Kalshi.
    
    Note: Kalshi requires auth for most endpoints as of 2024.
    This function returns mock/demo data if the API returns 401/403,
    so the app still renders something meaningful in V1.
    """
    try:
        params = {
            "limit": limit,
            "status": "open",
            "series_ticker": "KXWEATHER",
        }
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(f"{KALSHI_BASE}/markets", params=params)
            if resp.status_code in (401, 403):
                return _demo_weather_markets()
            resp.raise_for_status()
            data = resp.json()

        markets = []
        for m in data.get("markets", []):
            markets.append(_normalize_market(m))
        return markets if markets else _demo_weather_markets()
    except Exception:
        return _demo_weather_markets()


def _normalize_market(m: dict) -> dict[str, Any]:
    yes_price = m.get("yes_ask", m.get("last_price", 50)) / 100
    return {
        "ticker": m.get("ticker", ""),
        "title": m.get("title", m.get("subtitle", "")),
        "yes_price": yes_price,
        "close_time": m.get("close_time"),
        "city": _extract_city(m.get("title", "") + " " + m.get("subtitle", "")),
    }


def _extract_city(text: str) -> str:
    text_lower = text.lower()
    for city in ["new york", "nyc", "los angeles", "chicago", "houston", "phoenix"]:
        if city in text_lower:
            city_map = {"new york": "NYC", "nyc": "NYC", "los angeles": "LA",
                        "chicago": "Chicago", "houston": "Houston", "phoenix": "Phoenix"}
            return city_map[city]
    return "Unknown"


def _demo_weather_markets() -> list[dict[str, Any]]:
    """
    Demo weather markets for V1 when Kalshi auth is unavailable.
    Prices are illustrative — real integration requires Kalshi API key.
    """
    return [
        {
            "ticker": "KXRAIN-NYC-20260305",
            "title": "Will it rain in New York City on March 5?",
            "yes_price": 0.42,
            "close_time": "2026-03-05T23:59:00Z",
            "city": "NYC",
        },
        {
            "ticker": "KXRAIN-CHI-20260305",
            "title": "Will it rain in Chicago on March 5?",
            "yes_price": 0.55,
            "close_time": "2026-03-05T23:59:00Z",
            "city": "Chicago",
        },
        {
            "ticker": "KXSNOW-CHI-20260306",
            "title": "Will Chicago receive 1+ inch of snow on March 6?",
            "yes_price": 0.18,
            "close_time": "2026-03-06T23:59:00Z",
            "city": "Chicago",
        },
        {
            "ticker": "KXRAIN-LA-20260305",
            "title": "Will it rain in Los Angeles on March 5?",
            "yes_price": 0.12,
            "close_time": "2026-03-05T23:59:00Z",
            "city": "LA",
        },
        {
            "ticker": "KXHEAT-PHX-20260307",
            "title": "Will Phoenix reach 90°F on March 7?",
            "yes_price": 0.31,
            "close_time": "2026-03-07T23:59:00Z",
            "city": "Phoenix",
        },
        {
            "ticker": "KXRAIN-HOU-20260305",
            "title": "Will it rain in Houston on March 5?",
            "yes_price": 0.48,
            "close_time": "2026-03-05T23:59:00Z",
            "city": "Houston",
        },
    ]
