import { Clock, AlertTriangle, CheckCircle } from 'lucide-react'
import { cn, formatRUL } from '../../lib/utils'

interface RULClockProps {
  hours: number | null
  confidence: number | null
  failureProbability: number | null
  machineName: string
}

export function RULClock({ hours, confidence, failureProbability, machineName }: RULClockProps) {
  const getStatus = () => {
    if (!hours || !failureProbability) return 'unknown'
    if (failureProbability > 0.7 || hours < 24) return 'critical'
    if (failureProbability > 0.4 || hours < 72) return 'warning'
    return 'healthy'
  }

  const status = getStatus()

  return (
    <div className={cn(
      "card border-2",
      status === 'critical' && "border-critical bg-critical/5 animate-pulse",
      status === 'warning' && "border-warning bg-warning/5",
      status === 'healthy' && "border-healthy/30 bg-healthy/5",
      status === 'unknown' && "border-border"
    )}>
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-semibold">{machineName}</h3>
        {status === 'critical' && <AlertTriangle className="w-5 h-5 text-critical animate-bounce" />}
        {status === 'warning' && <AlertTriangle className="w-5 h-5 text-warning" />}
        {status === 'healthy' && <CheckCircle className="w-5 h-5 text-healthy" />}
      </div>

      <div className="text-center mb-4">
        <div className="flex items-center justify-center gap-2 mb-1">
          <Clock className={cn(
            "w-6 h-6",
            status === 'critical' && "text-critical",
            status === 'warning' && "text-warning",
            status === 'healthy' && "text-healthy"
          )} />
          <span className="text-sm text-gray-400">Remaining Useful Life</span>
        </div>
        <div className={cn(
          "text-4xl font-bold font-mono",
          status === 'critical' && "text-critical",
          status === 'warning' && "text-warning",
          status === 'healthy' && "text-healthy"
        )}>
          {formatRUL(hours)}
        </div>
      </div>

      <div className="grid grid-cols-2 gap-4 text-center">
        <div>
          <p className="text-xs text-gray-400">Confidence</p>
          <p className="font-mono font-bold">{confidence ? `${(confidence * 100).toFixed(0)}%` : 'N/A'}</p>
        </div>
        <div>
          <p className="text-xs text-gray-400">Failure Risk</p>
          <p className={cn(
            "font-mono font-bold",
            failureProbability && failureProbability > 0.7 && "text-critical",
            failureProbability && failureProbability > 0.4 && failureProbability <= 0.7 && "text-warning",
            failureProbability && failureProbability <= 0.4 && "text-healthy"
          )}>
            {failureProbability ? `${(failureProbability * 100).toFixed(0)}%` : 'N/A'}
          </p>
        </div>
      </div>
    </div>
  )
}
