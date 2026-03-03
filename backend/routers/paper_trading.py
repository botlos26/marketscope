"""Paper trading router — simulated trades with virtual $30 bankroll."""
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Literal, Optional

router = APIRouter(tags=["paper-trading"])

DATA_DIR = Path(__file__).parent.parent / "data"
PORTFOLIO_FILE = DATA_DIR / "portfolio.json"

INITIAL_BANKROLL = 30.00


def _load_portfolio() -> dict:
    DATA_DIR.mkdir(exist_ok=True)
    if not PORTFOLIO_FILE.exists():
        default = {
            "bankroll_initial": INITIAL_BANKROLL,
            "bankroll_remaining": INITIAL_BANKROLL,
            "total_invested": 0.0,
            "total_pnl": 0.0,
            "total_pnl_pct": 0.0,
            "positions": [],
            "closed_positions": [],
            "last_updated": datetime.now(timezone.utc).isoformat(),
        }
        PORTFOLIO_FILE.write_text(json.dumps(default, indent=2))
        return default
    return json.loads(PORTFOLIO_FILE.read_text())


def _save_portfolio(portfolio: dict) -> None:
    portfolio["last_updated"] = datetime.now(timezone.utc).isoformat()
    PORTFOLIO_FILE.write_text(json.dumps(portfolio, indent=2))


def _recalc_summary(portfolio: dict) -> dict:
    positions = portfolio.get("positions", [])
    total_invested = sum(p["cost_basis"] for p in positions)
    total_value = sum(p["current_value"] for p in positions)
    total_pnl = total_value - total_invested
    pnl_pct = (total_pnl / total_invested * 100) if total_invested > 0 else 0.0
    portfolio["total_invested"] = round(total_invested, 4)
    portfolio["total_pnl"] = round(total_pnl, 4)
    portfolio["total_pnl_pct"] = round(pnl_pct, 2)
    return portfolio


class TradeRequest(BaseModel):
    market_id: str = Field(..., description="Polymarket market ID")
    market_question: str = Field(..., description="Human-readable question")
    side: Literal["YES", "NO"] = Field(..., description="Which side to buy")
    amount_usd: float = Field(..., gt=0, le=30, description="Amount in virtual USD to bet")
    entry_price: float = Field(..., gt=0, lt=1, description="Current market price (0-1)")
    resolution_date: Optional[str] = Field(None, description="ISO date when market resolves")
    notes: Optional[str] = Field(None, description="Trade rationale")


@router.get("/paper-trading/portfolio")
async def get_portfolio():
    """Return current simulated paper trading portfolio."""
    portfolio = _load_portfolio()
    _recalc_summary(portfolio)
    return portfolio


@router.get("/paper-trading/trades")
async def get_trades():
    """Return full trade history (open + closed positions)."""
    portfolio = _load_portfolio()
    return {
        "open": portfolio.get("positions", []),
        "closed": portfolio.get("closed_positions", []),
        "total_trades": len(portfolio.get("positions", [])) + len(portfolio.get("closed_positions", [])),
    }


@router.post("/paper-trading/trade")
async def place_trade(trade: TradeRequest):
    """Place a simulated paper trade. No real money involved."""
    portfolio = _load_portfolio()

    remaining = portfolio.get("bankroll_remaining", 0.0)
    if trade.amount_usd > remaining:
        raise HTTPException(
            status_code=400,
            detail=f"Insufficient virtual bankroll. Remaining: ${remaining:.2f}, requested: ${trade.amount_usd:.2f}",
        )

    shares = trade.amount_usd / trade.entry_price

    position = {
        "id": f"trade_{uuid.uuid4().hex[:8]}",
        "market_id": trade.market_id,
        "market_question": trade.market_question,
        "side": trade.side,
        "entry_price": trade.entry_price,
        "current_price": trade.entry_price,  # starts same as entry
        "shares": round(shares, 4),
        "cost_basis": trade.amount_usd,
        "current_value": trade.amount_usd,
        "pnl": 0.0,
        "pnl_pct": 0.0,
        "status": "open",
        "entry_date": datetime.now(timezone.utc).date().isoformat(),
        "resolution_date": trade.resolution_date,
        "notes": trade.notes,
    }

    portfolio["positions"].append(position)
    portfolio["bankroll_remaining"] = round(remaining - trade.amount_usd, 4)
    _recalc_summary(portfolio)
    _save_portfolio(portfolio)

    return {
        "success": True,
        "trade_id": position["id"],
        "position": position,
        "bankroll_remaining": portfolio["bankroll_remaining"],
    }
