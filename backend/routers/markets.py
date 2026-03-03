"""Markets router — Polymarket aggregation endpoints."""
from fastapi import APIRouter, Query, HTTPException
from services.polymarket import fetch_markets, search_markets

router = APIRouter(tags=["markets"])


@router.get("/markets")
async def get_markets(limit: int = Query(default=50, ge=1, le=100)):
    """Return top markets from Polymarket sorted by volume."""
    try:
        markets = await fetch_markets(limit=limit)
        return {"markets": markets, "count": len(markets)}
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch markets: {str(e)}")


@router.get("/markets/search")
async def search(q: str = Query(..., min_length=1, description="Search query")):
    """Search active markets by keyword."""
    try:
        markets = await search_markets(query=q)
        return {"markets": markets, "count": len(markets), "query": q}
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Search failed: {str(e)}")
