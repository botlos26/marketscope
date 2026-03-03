import { useState, useEffect } from 'react'
import EdgeBadge from '../components/EdgeBadge'
import { api, type WeatherEdge } from '../api/client'

function formatDate(d: string | null): string {
  if (!d) return '—'
  try {
    return new Date(d).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
  } catch {
    return d
  }
}

export default function WeatherEdgePage() {
  const [data, setData] = useState<WeatherEdge[]>([])
  const [meta, setMeta] = useState<{ threshold_pct: number; cities_checked: string[]; markets_checked: number } | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    api.getWeatherEdge()
      .then((res) => {
        setData(res.edges)
        setMeta({ threshold_pct: res.threshold_pct, cities_checked: res.cities_checked, markets_checked: res.markets_checked })
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }, [])

  return (
    <div>
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-white mb-1">⚡ Weather Edge Finder</h1>
        <p className="text-gray-500 text-sm">
          Markets where NWS forecast probability diverges from Kalshi market price by &gt;15%
        </p>
        {meta && (
          <p className="text-xs text-gray-600 mt-1">
            Checked {meta.markets_checked} markets across {meta.cities_checked.join(', ')} · {meta.threshold_pct}% threshold
          </p>
        )}
      </div>

      {loading && (
        <div className="space-y-3">
          {Array.from({ length: 4 }).map((_, i) => (
            <div key={i} className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-xl p-5 h-20 animate-pulse" />
          ))}
        </div>
      )}

      {error && (
        <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-6 text-center">
          <p className="text-red-400 font-medium">Failed to load weather edge data</p>
          <p className="text-gray-500 text-sm mt-1">{error}</p>
        </div>
      )}

      {!loading && !error && data.length === 0 && (
        <div className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-xl p-12 text-center">
          <p className="text-gray-400 text-lg">No edges found right now</p>
          <p className="text-gray-600 text-sm mt-1">
            All weather market prices are within 15% of NWS forecast probabilities.
          </p>
        </div>
      )}

      {!loading && !error && data.length > 0 && (
        <div className="space-y-3">
          {data.map((edge) => (
            <div
              key={edge.ticker}
              className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-xl p-5 hover:border-[#3a3a3a] transition-colors"
            >
              <div className="flex flex-col sm:flex-row sm:items-center gap-3">
                {/* Left: question */}
                <div className="flex-1">
                  <p className="text-sm font-medium text-gray-100 leading-snug">{edge.question}</p>
                  <p className="text-xs text-gray-500 mt-1">
                    {edge.city} · Resolves {formatDate(edge.resolution_date)}
                    {edge.forecast_summary ? ` · NWS: ${edge.forecast_summary}` : ''}
                  </p>
                </div>

                {/* Right: prices + badge */}
                <div className="flex items-center gap-4 flex-shrink-0">
                  <div className="text-center">
                    <div className="text-xs text-gray-500 mb-0.5">Market</div>
                    <div className="text-sm font-bold text-white">{Math.round(edge.market_price * 100)}%</div>
                  </div>
                  <div className="text-center">
                    <div className="text-xs text-gray-500 mb-0.5">NWS</div>
                    <div className="text-sm font-bold text-white">{Math.round(edge.model_price * 100)}%</div>
                  </div>
                  <EdgeBadge direction={edge.direction} edgePct={edge.edge_pct} />
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
