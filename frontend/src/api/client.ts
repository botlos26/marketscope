const BASE = '/api'

export interface Market {
  id: string
  question: string
  volume: number
  outcomePrices: number[]
  endDate: string | null
  category: string
  active: boolean
  slug: string | null
}

export interface MarketsResponse {
  markets: Market[]
  count: number
  query?: string
}

export interface WeatherEdge {
  ticker: string
  question: string
  city: string
  market_price: number
  model_price: number
  edge_score: number
  edge_pct: number
  direction: 'buy_yes' | 'buy_no'
  resolution_date: string | null
  forecast_summary: string
}

export interface WeatherEdgeResponse {
  edges: WeatherEdge[]
  count: number
  threshold_pct: number
  cities_checked: string[]
  markets_checked: number
}

async function apiFetch<T>(path: string): Promise<T> {
  const res = await fetch(`${BASE}${path}`)
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error(err.detail || 'Request failed')
  }
  return res.json()
}

export const api = {
  getMarkets: (limit = 50) =>
    apiFetch<MarketsResponse>(`/markets?limit=${limit}`),

  searchMarkets: (q: string) =>
    apiFetch<MarketsResponse>(`/markets/search?q=${encodeURIComponent(q)}`),

  getWeatherEdge: () =>
    apiFetch<WeatherEdgeResponse>('/weather/edge'),
}
