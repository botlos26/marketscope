import MarketCard from './MarketCard'
import type { Market } from '../api/client'

interface MarketListProps {
  markets: Market[]
  loading: boolean
  error: string | null
}

export default function MarketList({ markets, loading, error }: MarketListProps) {
  if (loading) {
    return (
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
        {Array.from({ length: 12 }).map((_, i) => (
          <div key={i} className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-xl p-4 h-44 animate-pulse" />
        ))}
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-6 text-center">
        <p className="text-red-400 font-medium">Failed to load markets</p>
        <p className="text-gray-500 text-sm mt-1">{error}</p>
      </div>
    )
  }

  if (markets.length === 0) {
    return (
      <div className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-xl p-12 text-center">
        <p className="text-gray-400 text-lg">No markets found</p>
        <p className="text-gray-600 text-sm mt-1">Try a different filter or search term</p>
      </div>
    )
  }

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
      {markets.map((m) => (
        <MarketCard key={m.id} market={m} />
      ))}
    </div>
  )
}
