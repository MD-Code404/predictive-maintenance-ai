import { 
  Thermometer, Activity, Gauge, RotateCw, Wind, 
  Zap, Volume2, Droplet, Waves, CloudRain 
} from 'lucide-react'
import { SensorReading, SensorType, SENSOR_LABELS } from '../../types'
import { cn } from '../../lib/utils'

const iconMap: Record<SensorType, React.ReactNode> = {
  temperature: <Thermometer className="w-5 h-5" />,
  vibration: <Activity className="w-5 h-5" />,
  pressure: <Gauge className="w-5 h-5" />,
  rotation_speed: <RotateCw className="w-5 h-5" />,
  gas_concentration: <Wind className="w-5 h-5" />,
  power_consumption: <Zap className="w-5 h-5" />,
  acoustic_level: <Volume2 className="w-5 h-5" />,
  oil_quality: <Droplet className="w-5 h-5" />,
  flow_rate: <Waves className="w-5 h-5" />,
  humidity: <CloudRain className="w-5 h-5" />
}

interface SensorCardProps {
  reading: SensorReading
  compact?: boolean
}

export function SensorCard({ reading, compact = false }: SensorCardProps) {
  const alertClass = {
    normal: 'border-healthy/30 bg-healthy/5',
    warning: 'border-warning/30 bg-warning/5',
    critical: 'border-critical/30 bg-critical/5 animate-pulse',
    emergency: 'border-critical/30 bg-critical/10 animate-blink'
  }[reading.alert_level]

  const textClass = {
    normal: 'text-healthy',
    warning: 'text-warning',
    critical: 'text-critical',
    emergency: 'text-critical'
  }[reading.alert_level]

  if (compact) {
    return (
      <div className={cn("flex items-center justify-between p-2 rounded border", alertClass)}>
        <div className="flex items-center gap-2">
          <span className={textClass}>{iconMap[reading.sensor_type]}</span>
          <span className="text-sm text-gray-400">{SENSOR_LABELS[reading.sensor_type]}</span>
        </div>
        <span className={cn("font-mono font-bold", textClass)}>
          {reading.value} {reading.unit}
        </span>
      </div>
    )
  }

  return (
    <div className={cn("card border", alertClass)}>
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center gap-2">
          <span className={textClass}>{iconMap[reading.sensor_type]}</span>
          <span className="text-sm font-medium">{SENSOR_LABELS[reading.sensor_type]}</span>
        </div>
        <span className={cn(
          "alert-badge",
          reading.alert_level === 'normal' && "alert-badge-normal",
          reading.alert_level === 'warning' && "alert-badge-warning",
          (reading.alert_level === 'critical' || reading.alert_level === 'emergency') && "alert-badge-critical"
        )}>
          {reading.alert_level}
        </span>
      </div>
      <div className={cn("sensor-value", textClass)}>
        {reading.value} <span className="text-lg text-gray-400">{reading.unit}</span>
      </div>
    </div>
  )
}
