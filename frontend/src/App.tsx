import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import WeatherEdge from './pages/WeatherEdge'

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-[#0d0d0d] text-gray-100">
        {/* Header */}
        <header className="border-b border-[#2a2a2a] px-6 py-4 flex items-center gap-8">
          <div className="flex items-center gap-2">
            <span className="text-2xl font-bold tracking-tight text-white">MarketScope</span>
            <span className="text-xs bg-indigo-500/20 text-indigo-400 px-2 py-0.5 rounded font-medium">BETA</span>
          </div>
          <nav className="flex gap-6 text-sm">
            <NavLink
              to="/"
              end
              className={({ isActive }) =>
                isActive ? 'text-white font-medium' : 'text-gray-400 hover:text-white transition-colors'
              }
            >
              Markets
            </NavLink>
            <NavLink
              to="/weather-edge"
              className={({ isActive }) =>
                isActive ? 'text-white font-medium' : 'text-gray-400 hover:text-white transition-colors'
              }
            >
              ⚡ Weather Edge
            </NavLink>
          </nav>
        </header>

        {/* Content */}
        <main className="px-6 py-8 max-w-7xl mx-auto">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/weather-edge" element={<WeatherEdge />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
