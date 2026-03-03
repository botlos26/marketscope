# PRD.md — MarketScope MVP

**Version:** 0.1  
**Last updated:** 2026-03-02  
**Status:** In Development

---

## Overview

MarketScope is a prediction market intelligence dashboard that aggregates markets from Polymarket and Kalshi, surfaces volume-sorted opportunities, and flags statistically mispriced weather markets by comparing market prices against NWS forecast probabilities.

## Problem

Prediction market participants have no unified view across platforms, and no lightweight tool to surface obvious mispricings between market prices and publicly available forecast data (e.g., NWS weather probabilities vs. Kalshi weather markets).

## Target User

- Prediction market traders (Polymarket / Kalshi)
- People curious about forecasting and market efficiency
- Moso (internal tooling, V1)

## MVP Scope

### Core Features

**1. Market Dashboard**
- Aggregated list of top 50 Polymarket markets sorted by volume
- Filter by category: All / Sports / Politics / Crypto / Weather
- Each card shows: question (truncated), YES% price, volume, category, resolution date

**2. Market Search**
- Keyword search across active markets via `/api/markets/search?q=`

**3. Weather Edge Finder**
- Fetches active weather markets from Kalshi
- Compares against NWS 7-day forecasts for NYC, LA, Chicago, Houston, Phoenix
- Flags markets where |market_price - nws_probability| > 15%
- Shows edge direction: Buy YES (green) or Buy NO (red)

### Non-Goals (V1)
- User accounts
- Portfolio tracking
- Alerts / push notifications
- Historical market data
- Kalshi general markets (only weather in V1)

## User Flows

```
Dashboard → Browse markets → Filter by category
Dashboard → Search markets by keyword
Nav → Weather Edge Finder → View flagged opportunities → See edge direction
```

## Success Metrics (V1)
- Markets load in < 2s
- Weather edge page returns results or meaningful empty state
- Zero broken API calls on happy path
- Frontend builds with zero TypeScript errors

## Tech Stack

| Layer | Choice |
|-------|--------|
| Frontend | React + TypeScript + Vite + TailwindCSS |
| Backend | Python FastAPI |
| Data | Polymarket Gamma API, Kalshi REST, NWS API |
| DB | None (in-memory) |
| Auth | None |
