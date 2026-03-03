import { useState, useEffect, useCallback } from 'react'
import FilterBar, { type Category } from '../components/FilterBar'
import MarketList from '../components/MarketList'
import { api, type Market } from '../api/client'

export default function Dashboard() {
  const [markets, setMarkets] = useState<Market[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [category, setCategory] = useState<Category>('All')
  const [search, setSearch] = useState('')
  const [searchDebounce, setSearchDebounce] = useState('')

  // Debounce search input
  useEffect(() => {
    const t = setTimeout(() => setSearchDebounce(search), 400)
    return () => clearTimeout(t)
  }, [search])

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const data = searchDebounce
        ? await api.searchMarkets(searchDebounce)
        : await api.getMarkets(50)
      setMarkets(data.markets)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Unknown error')
    } finally {
      setLoading(false)
    }
  }, [searchDebounce])

  useEffect(() => {
    load()
  }, [load])

  const filtered = category === 'All'
    ? markets
    : markets.filter((m) => m.category === category)

  return (
    <div>
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-white mb-1">Markets</h1>
        <p className="text-gray-500 text-sm">Top 50 Polymarket markets by volume</p>
      </div>

      <FilterBar
        active={category}
        onChange={setCategory}
        searchValue={search}
        onSearchChange={setSearch}
      />

      {/* Stats bar */}
      {!loading && !error && (
        <p className="text-xs text-gray-600 mb-4">
          Showing {filtered.length} market{filtered.length !== 1 ? 's' : ''}
          {category !== 'All' ? ` in ${category}` : ''}
          {searchDebounce ? ` matching "${searchDebounce}"` : ''}
        </p>
      )}

      <MarketList markets={filtered} loading={loading} error={error} />
    </div>
  )
}
