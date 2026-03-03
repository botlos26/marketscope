"""NWS (National Weather Service) API client — no auth required."""
import httpx
from typing import Any

NWS_BASE = "https://api.weather.gov"

# NWS grid points for top 5 US cities
CITY_OFFICES = {
    "NYC": {"office": "OKX", "gridX": 33, "gridY": 37, "lat": 40.7128, "lon": -74.0060},
    "LA": {"office": "LOX", "gridX": 149, "gridY": 48, "lat": 34.0522, "lon": -118.2437},
    "Chicago": {"office": "LOT", "gridX": 76, "gridY": 73, "lat": 41.8781, "lon": -87.6298},
    "Houston": {"office": "HGX", "gridX": 66, "gridY": 98, "lat": 29.7604, "lon": -95.3698},
    "Phoenix": {"office": "PSR", "gridX": 159, "gridY": 56, "lat": 33.4484, "lon": -112.0740},
}


async def fetch_city_forecast(city: str) -> dict[str, Any]:
    """Fetch 7-day forecast for a city and extract precipitation probability."""
    config = CITY_OFFICES.get(city)
    if not config:
        return {"city": city, "precip_probability": None, "error": "Unknown city"}

    headers = {"User-Agent": "MarketScope/0.1 (contact@marketscope.dev)"}

    try:
        url = f"{NWS_BASE}/gridpoints/{config['office']}/{config['gridX']},{config['gridY']}/forecast"
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(url, headers=headers)
            resp.raise_for_status()
            data = resp.json()

        periods = data.get("properties", {}).get("periods", [])
        if not periods:
            return {"city": city, "precip_probability": None, "error": "No forecast data"}

        # Use the next daytime period
        next_period = next((p for p in periods if p.get("isDaytime", True)), periods[0])
        precip_pct = next_period.get("probabilityOfPrecipitation", {})
        precip_value = precip_pct.get("value") if isinstance(precip_pct, dict) else None

        return {
            "city": city,
            "precip_probability": precip_value / 100 if precip_value is not None else None,
            "short_forecast": next_period.get("shortForecast", ""),
            "temperature": next_period.get("temperature"),
            "temperature_unit": next_period.get("temperatureUnit", "F"),
            "period_name": next_period.get("name", ""),
            "start_time": next_period.get("startTime"),
            "end_time": next_period.get("endTime"),
        }
    except Exception as e:
        return {"city": city, "precip_probability": None, "error": str(e)}


async def fetch_all_cities() -> dict[str, dict[str, Any]]:
    """Fetch forecasts for all 5 cities concurrently."""
    import asyncio
    tasks = [fetch_city_forecast(city) for city in CITY_OFFICES]
    results = await asyncio.gather(*tasks)
    return {r["city"]: r for r in results}
