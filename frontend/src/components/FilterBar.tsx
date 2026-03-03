const CATEGORIES = ['All', 'Sports', 'Politics', 'Crypto', 'Weather', 'Other'] as const
export type Category = typeof CATEGORIES[number]

interface FilterBarProps {
  active: Category
  onChange: (cat: Category) => void
  searchValue: string
  onSearchChange: (v: string) => void
}

export default function FilterBar({ active, onChange, searchValue, onSearchChange }: FilterBarProps) {
  return (
    <div className="flex flex-col sm:flex-row gap-3 mb-6">
      {/* Search */}
      <input
        type="text"
        placeholder="Search markets..."
        value={searchValue}
        onChange={(e) => onSearchChange(e.target.value)}
        className="bg-[#1a1a1a] border border-[#2a2a2a] rounded-lg px-4 py-2 text-sm text-gray-100 placeholder-gray-500 focus:outline-none focus:border-indigo-500 w-full sm:w-64 transition-colors"
      />

      {/* Category pills */}
      <div className="flex gap-2 flex-wrap">
        {CATEGORIES.map((cat) => (
          <button
            key={cat}
            onClick={() => onChange(cat)}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              active === cat
                ? 'bg-indigo-500 text-white'
                : 'bg-[#1a1a1a] text-gray-400 hover:text-white hover:bg-[#252525]'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>
    </div>
  )
}
