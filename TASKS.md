# TASKS.md — MarketScope

**Project:** MarketScope  
**Contract:** PROJECT_CONTRACT.md  
**Last updated:** 2026-03-02

---

## Milestone 1.0 — MVP Scaffold ✅

> Goal: Full project structure, working backend API, working frontend shell.

### 1.1 — Repo & Project Setup ✅
- [x] Create repo structure
- [x] Git init with `feature/mvp-scaffold` branch
- [x] Fill PROJECT_CONTRACT.md from master template
- [x] Write PRD.md
- [x] Write TASKS.md

**Acceptance criteria:** Repo exists, all root docs present.

### 1.2 — Backend: FastAPI App ✅
- [x] `main.py` with FastAPI app, CORS enabled
- [x] `routers/markets.py` — `/api/markets` + `/api/markets/search`
- [x] `routers/weather.py` — `/api/weather/edge`
- [x] `services/polymarket.py` — Gamma API client
- [x] `services/kalshi.py` — Kalshi public API client
- [x] `services/nws.py` — NWS weather API client
- [x] `requirements.txt`

**Acceptance criteria:** `uvicorn main:app --reload` runs with zero errors.

### 1.3 — Frontend: React App ✅
- [x] Vite + React + TypeScript scaffold
- [x] TailwindCSS configured
- [x] `App.tsx` with routing (Dashboard / WeatherEdge)
- [x] `components/MarketCard.tsx`
- [x] `components/MarketList.tsx`
- [x] `components/EdgeBadge.tsx`
- [x] `components/FilterBar.tsx`
- [x] `pages/Dashboard.tsx`
- [x] `pages/WeatherEdge.tsx`
- [x] `api/client.ts` — typed API client

**Acceptance criteria:** `npm run dev` runs with zero errors.

### 1.4 — Integration & Push ✅
- [x] End-to-end: frontend calls backend, data renders
- [x] Commit to `feature/mvp-scaffold`
- [x] Push to GitHub

---

## Milestone 2.0 — Polish & Hardening (Planned)

### 2.1 — Error States
- [ ] Loading spinners on all async operations
- [ ] Empty state components for no results
- [ ] Error banner for failed API calls

### 2.2 — Caching Layer
- [ ] In-memory TTL cache on backend (30s for markets, 5min for weather)
- [ ] Avoid hammering Polymarket/NWS on every request

### 2.3 — Kalshi Auth (if needed)
- [ ] Investigate Kalshi API auth requirements for weather market data
- [ ] Add API key support if required

### 2.4 — Tests
- [ ] Unit tests for edge score calculation in `weather.py`
- [ ] Unit tests for Polymarket data transform

---

## Backlog / RFC Required

- Multi-exchange arbitrage detection
- User portfolios
- Alerts (price threshold notifications)
- Historical data storage (Postgres)
- Auth (Clerk or Firebase)
