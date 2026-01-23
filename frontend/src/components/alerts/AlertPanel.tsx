import { AlertTriangle, Bell, CheckCircle, X } from 'lucide-react'
import { Alert } from '../../types'
import { cn, formatTimestamp } from '../../lib/utils'

interface AlertPanelProps {
  alerts: Alert[]
  onAcknowledge?: (alertId: string) => void
}

export function AlertPanel({ alerts, onAcknowledge }: AlertPanelProps) {
  const sortedAlerts = [...alerts].sort((a, b) => {
    const levelOrder = { emergency: 0, critical: 1, warning: 2, normal: 3 }
    return levelOrder[a.alert_level] - levelOrder[b.alert_level]
  })

  if (alerts.length === 0) {
    return (
      <div className="card text-center py-8">
        <CheckCircle className="w-12 h-12 text-healthy mx-auto mb-3" />
        <p className="text-gray-400">All systems operating normally</p>
      </div>
    )
  }

  return (
    <div className="space-y-2 max-h-96 overflow-y-auto">
      {sortedAlerts.map((alert) => (
        <div
          key={alert.id}
          className={cn(
            "card border flex items-start gap-3",
            alert.alert_level === 'critical' && "border-critical bg-critical/10 animate-pulse",
            alert.alert_level === 'emergency' && "border-critical bg-critical/20 animate-blink",
            alert.alert_level === 'warning' && "border-warning bg-warning/10",
            alert.acknowledged && "opacity-60"
          )}
        >
          <div className={cn(
            "p-2 rounded-lg flex-shrink-0",
            alert.alert_level === 'critical' || alert.alert_level === 'emergency' 
              ? "bg-critical/20 text-critical" 
              : "bg-warning/20 text-warning"
          )}>
            {alert.alert_level === 'critical' || alert.alert_level === 'emergency' 
              ? <AlertTriangle className="w-5 h-5" /> 
              : <Bell className="w-5 h-5" />}
          </div>

          <div className="flex-1 min-w-0">
            <div className="flex items-center justify-between gap-2">
              <span className={cn(
                "alert-badge",
                alert.alert_level === 'warning' && "alert-badge-warning",
                (alert.alert_level === 'critical' || alert.alert_level === 'emergency') && "alert-badge-critical"
              )}>
                {alert.alert_level}
              </span>
              <span className="text-xs text-gray-400">{formatTimestamp(alert.timestamp)}</span>
            </div>
            <p className="text-sm mt-1 break-words">{alert.message}</p>
            <p className="text-xs text-gray-400 mt-1">
              Value: {alert.value} | Threshold: {alert.threshold}
            </p>
          </div>

          {onAcknowledge && !alert.acknowledged && (
            <button
              onClick={() => onAcknowledge(alert.id)}
              className="p-1 hover:bg-border rounded transition-colors flex-shrink-0"
              title="Acknowledge"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>
      ))}
    </div>
  )
}
