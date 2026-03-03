interface EdgeBadgeProps {
  direction: 'buy_yes' | 'buy_no'
  edgePct: number
}

export default function EdgeBadge({ direction, edgePct }: EdgeBadgeProps) {
  const isBuyYes = direction === 'buy_yes'
  return (
    <span
      className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-xs font-bold ${
        isBuyYes
          ? 'bg-green-500/20 text-green-400'
          : 'bg-red-500/20 text-red-400'
      }`}
    >
      {isBuyYes ? '▲' : '▼'} {isBuyYes ? 'BUY YES' : 'BUY NO'} +{edgePct.toFixed(1)}%
    </span>
  )
}
