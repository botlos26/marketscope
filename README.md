# MarketScope

> Prediction market intelligence dashboard — aggregates Polymarket + Kalshi and flags mispriced weather opportunities.

## Stack

| Layer | Tech |
|-------|------|
| Frontend | React + TypeScript + Vite + TailwindCSS |
| Backend | Python FastAPI |
| Data | Polymarket Gamma API, Kalshi REST, NWS Weather API |
| DB | None (in-memory, V1) |

## Quick Start

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
# API at http://localhost:8000
# Docs at http://localhost:8000/docs
```

### Frontend
```bash
cd frontend
npm install
npm run dev
# App at http://localhost:5173
```

> The frontend proxies `/api/*` to `localhost:8000` via Vite.

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/markets` | Top 50 Polymarket markets by volume |
| `GET /api/markets/search?q=` | Search markets by keyword |
| `GET /api/weather/edge` | Flagged weather market mispricings vs NWS |
| `GET /health` | Health check |
| `GET /docs` | Swagger UI |

## Notes

- **Kalshi auth:** Kalshi's REST API requires authentication as of 2024. The weather edge endpoint uses demo data when auth fails. To enable real data, add a `KALSHI_API_KEY` env var and update `services/kalshi.py`.
- **NWS API:** Free, no auth. Occasionally slow. Grid coordinates are hardcoded for NYC, LA, Chicago, Houston, Phoenix.
- **Edge threshold:** Currently 15%. Configurable in `routers/weather.py` → `EDGE_THRESHOLD`.

## Project Docs

- [PRD.md](./PRD.md) — Product requirements
- [TASKS.md](./TASKS.md) — Milestone tracker
- [PROJECT_CONTRACT.md](./PROJECT_CONTRACT.md) — Engineering contract
