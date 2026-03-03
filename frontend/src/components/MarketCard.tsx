import type { Market } from '../api/client'

const CATEGORY_COLORS: Record<string, string> = {
  Sports: 'bg-blue-500/20 text-blue-400',
  Politics: 'bg-red-500/20 text-red-400',
  Crypto: 'bg-yellow-500/20 text-yellow-400',
  Weather: 'bg-cyan-500/20 text-cyan-400',
  Other: 'bg-gray-500/20 text-gray-400',
}

function formatVolume(vol: number): string {
  if (vol >= 1_000_000) return `$${(vol / 1_000_000).toFixed(1)}M`
  if (vol >= 1_000) return `$${(vol / 1_000).toFixed(0)}K`
  return `$${vol.toFixed(0)}`
}

function formatDate(d: string | null): string {
  if (!d) return '—'
  try {
    return new Date(d).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
  } catch {
    return d
  }
}

export default function MarketCard({ market }: { market: Market }) {
  const yesPrice = market.outcomePrices[0] ?? null
  const colorClass = CATEGORY_COLORS[market.category] ?? CATEGORY_COLORS.Other

  return (
    <div className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-xl p-4 hover:border-[#3a3a3a] transition-colors flex flex-col gap-3">
      {/* Question */}
      <p className="text-sm text-gray-100 font-medium leading-snug line-clamp-3">
        {market.question}
      </p>

      {/* Badges row */}
      <div className="flex items-center gap-2 flex-wrap mt-auto">
        <span className={`text-xs px-2 py-0.5 rounded font-medium ${colorClass}`}>
          {market.category}
        </span>
        {market.volume > 0 && (
          <span className="text-xs bg-[#252525] text-gray-400 px-2 py-0.5 rounded">
            {formatVolume(market.volume)}
          </span>
        )}
      </div>

      {/* Price + Date */}
      <div className="flex items-center justify-between pt-1 border-t border-[#252525]">
        <div>
          {yesPrice !== null ? (
            <span className={`text-lg font-bold ${yesPrice >= 0.5 ? 'text-green-400' : 'text-gray-300'}`}>
              {Math.round(yesPrice * 100)}%
            </span>
          ) : (
            <span className="text-sm text-gray-500">—</span>
          )}
          <span className="text-xs text-gray-500 ml-1">YES</span>
        </div>
        <span className="text-xs text-gray-500">{formatDate(market.endDate)}</span>
      </div>
    </div>
  )
}
