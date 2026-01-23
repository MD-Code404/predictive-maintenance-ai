import { Activity, Bell, Settings } from 'lucide-react'
import { useSensorStore } from '../../stores/sensorStore'
import { cn } from '../../lib/utils'

export function Header() {
  const { isConnected, alerts } = useSensorStore()
  const criticalCount = alerts.filter(a => a.alert_level === 'critical').length

  return (
    <header className="bg-card border-b border-border px-6 py-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <Activity className="w-8 h-8 text-primary" />
          <div>
            <h1 className="text-xl font-bold">PredictiveMaint AI</h1>
            <p className="text-sm text-gray-400">Industrial Monitoring Dashboard</p>
          </div>
        </div>

        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <div className={cn(
              "w-2 h-2 rounded-full",
              isConnected ? "bg-healthy" : "bg-critical animate-pulse"
            )} />
            <span className="text-sm text-gray-400">
              {isConnected ? 'Connected' : 'Disconnected'}
            </span>
          </div>

          <button className="relative p-2 hover:bg-border rounded-lg transition-colors">
            <Bell className="w-5 h-5" />
            {criticalCount > 0 && (
              <span className="absolute -top-1 -right-1 w-5 h-5 bg-critical rounded-full text-xs flex items-center justify-center animate-pulse">
                {criticalCount}
              </span>
            )}
          </button>

          <button className="p-2 hover:bg-border rounded-lg transition-colors">
            <Settings className="w-5 h-5" />
          </button>
        </div>
      </div>
    </header>
  )
}
