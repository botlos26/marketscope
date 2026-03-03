from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import markets, weather, paper_trading

app = FastAPI(
    title="MarketScope API",
    description="Prediction market intelligence — Polymarket + Kalshi aggregator",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(markets.router, prefix="/api")
app.include_router(weather.router, prefix="/api")
app.include_router(paper_trading.router, prefix="/api")


@app.get("/")
async def root():
    return {"status": "ok", "service": "MarketScope API", "version": "0.1.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
