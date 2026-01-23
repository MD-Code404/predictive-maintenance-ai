import { Server, AlertTriangle, CheckCircle, Clock } from 'lucide-react'
import { useSensorStore } from '../../stores/sensorStore'
import { StatsCard } from './StatsCard'
import { MachineCard } from './MachineCard'
import { AlertPanel } from '../alerts/AlertPanel'

export function Dashboard() {
  const { machines, alerts } = useSensorStore()
  
  const healthyCount = machines.filter(m => m.status === 'normal').length
  const warningCount = machines.filter(m => m.status === 'warning').length
  const criticalCount = machines.filter(m => m.status === 'critical' || m.status === 'emergency').length

  return (
    <div className="p-6 space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatsCard
          title="Total Machines"
          value={machines.length}
          icon={<Server className="w-6 h-6" />}
        />
        <StatsCard
          title="Healthy"
          value={healthyCount}
          icon={<CheckCircle className="w-6 h-6" />}
          variant="healthy"
        />
        <StatsCard
          title="Warning"
          value={warningCount}
          icon={<Clock className="w-6 h-6" />}
          variant="warning"
        />
        <StatsCard
          title="Critical"
          value={criticalCount}
          icon={<AlertTriangle className="w-6 h-6" />}
          variant="critical"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-4">
          <h2 className="text-lg font-semibold flex items-center gap-2">
            <Server className="w-5 h-5 text-primary" />
            Machine Status
          </h2>
          <div className="space-y-4">
            {machines.length === 0 ? (
              <div className="card text-center py-12">
                <Server className="w-12 h-12 text-gray-500 mx-auto mb-3" />
                <p className="text-gray-400">Connecting to sensors...</p>
              </div>
            ) : (
              machines.map((machine) => (
                <MachineCard key={machine.machine_id} machine={machine} />
              ))
            )}
          </div>
        </div>

        <div className="space-y-4">
          <h2 className="text-lg font-semibold flex items-center gap-2">
            <AlertTriangle className="w-5 h-5 text-warning" />
            Active Alerts ({alerts.length})
          </h2>
          <AlertPanel alerts={alerts} />
        </div>
      </div>
    </div>
  )
}
