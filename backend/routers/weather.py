"""Weather router — NWS + Kalshi edge detection."""
from fastapi import APIRouter, HTTPException
from services.kalshi import fetch_weather_markets
from services.nws import fetch_all_cities

router = APIRouter(tags=["weather"])

EDGE_THRESHOLD = 0.15  # 15% minimum edge to flag


@router.get("/weather/edge")
async def get_weather_edge():
    """
    Compare Kalshi weather market prices against NWS forecast probabilities.
    Returns markets where |market_price - nws_probability| > 15%.
    """
    try:
        kalshi_markets, city_forecasts = await _fetch_parallel()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Data fetch failed: {str(e)}")

    edges = []
    for market in kalshi_markets:
        city = market.get("city", "Unknown")
        forecast = city_forecasts.get(city, {})
        nws_prob = forecast.get("precip_probability")

        if nws_prob is None:
            continue

        market_price = market.get("yes_price", 0.5)
        edge_score = nws_prob - market_price
        abs_edge = abs(edge_score)

        if abs_edge >= EDGE_THRESHOLD:
            edges.append({
                "ticker": market.get("ticker"),
                "question": market.get("title"),
                "city": city,
                "market_price": round(market_price, 4),
                "model_price": round(nws_prob, 4),
                "edge_score": round(edge_score, 4),
                "edge_pct": round(abs_edge * 100, 1),
                "direction": "buy_yes" if edge_score > 0 else "buy_no",
                "resolution_date": market.get("close_time"),
                "forecast_summary": forecast.get("short_forecast", ""),
            })

    edges.sort(key=lambda x: abs(x["edge_score"]), reverse=True)

    return {
        "edges": edges,
        "count": len(edges),
        "threshold_pct": EDGE_THRESHOLD * 100,
        "cities_checked": list(city_forecasts.keys()),
        "markets_checked": len(kalshi_markets),
    }


async def _fetch_parallel():
    import asyncio
    return await asyncio.gather(fetch_weather_markets(), fetch_all_cities())
