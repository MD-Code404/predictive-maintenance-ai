import { useState } from 'react'
import { ChevronDown, ChevronUp } from 'lucide-react'
import { MachineStatus } from '../../types'
import { SensorCard } from '../sensors/SensorCard'
import { RULClock } from '../predictions/RULClock'
import { cn } from '../../lib/utils'

interface MachineCardProps {
  machine: MachineStatus
}

export function MachineCard({ machine }: MachineCardProps) {
  const [expanded, setExpanded] = useState(false)

  const statusColors = {
    normal: 'border-healthy/30',
    warning: 'border-warning/50',
    critical: 'border-critical animate-pulse',
    emergency: 'border-critical animate-blink'
  }

  return (
    <div className={cn("card border-2", statusColors[machine.status])}>
      <div 
        className="flex items-center justify-between cursor-pointer"
        onClick={() => setExpanded(!expanded)}
      >
        <div>
          <h3 className="font-semibold text-lg">{machine.machine_name}</h3>
          <p className="text-sm text-gray-400">{machine.machine_id}</p>
        </div>
        <div className="flex items-center gap-3">
          <span className={cn(
            "alert-badge",
            machine.status === 'normal' && "alert-badge-normal",
            machine.status === 'warning' && "alert-badge-warning",
            (machine.status === 'critical' || machine.status === 'emergency') && "alert-badge-critical"
          )}>
            {machine.status}
          </span>
          {expanded ? <ChevronUp className="w-5 h-5" /> : <ChevronDown className="w-5 h-5" />}
        </div>
      </div>

      {expanded && (
        <div className="mt-4 space-y-4">
          <RULClock
            hours={machine.rul_hours}
            confidence={machine.rul_confidence}
            failureProbability={machine.failure_probability}
            machineName={machine.machine_name}
          />
          
          <div>
            <h4 className="text-sm font-medium text-gray-400 mb-2">Sensor Readings</h4>
            <div className="grid grid-cols-2 gap-2">
              {machine.sensors.map((sensor) => (
                <SensorCard key={sensor.sensor_type} reading={sensor} compact />
              ))}
            </div>
          </div>
        </div>
      )}

      {!expanded && (
        <div className="mt-3 grid grid-cols-5 gap-2">
          {machine.sensors.slice(0, 5).map((sensor) => (
            <div 
              key={sensor.sensor_type}
              className={cn(
                "text-center p-2 rounded text-xs",
                sensor.alert_level === 'normal' && "bg-healthy/10 text-healthy",
                sensor.alert_level === 'warning' && "bg-warning/10 text-warning",
                (sensor.alert_level === 'critical' || sensor.alert_level === 'emergency') && "bg-critical/10 text-critical"
              )}
            >
              <div className="font-mono font-bold">{sensor.value}</div>
              <div className="text-gray-400">{sensor.unit}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
