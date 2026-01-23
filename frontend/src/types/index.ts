export type AlertLevel = 'normal' | 'warning' | 'critical' | 'emergency'

export type SensorType = 
  | 'temperature'
  | 'vibration'
  | 'pressure'
  | 'rotation_speed'
  | 'gas_concentration'
  | 'power_consumption'
  | 'acoustic_level'
  | 'oil_quality'
  | 'flow_rate'
  | 'humidity'

export interface SensorReading {
  sensor_type: SensorType
  value: number
  unit: string
  alert_level: AlertLevel
  timestamp: string
}

export interface MachineStatus {
  machine_id: string
  machine_name: string
  status: AlertLevel
  sensors: SensorReading[]
  rul_hours: number | null
  rul_confidence: number | null
  failure_probability: number | null
  last_maintenance: string | null
  next_recommended_maintenance: string | null
}

export interface Alert {
  id: string
  machine_id: string
  machine_name: string
  sensor_type: SensorType
  alert_level: AlertLevel
  message: string
  value: number
  threshold: number
  timestamp: string
  acknowledged: boolean
}

export interface PredictionResult {
  machine_id: string
  rul_hours: number
  confidence: number
  failure_probability: number
  trend: string
  recommended_action: string
}

export interface DashboardData {
  machines: MachineStatus[]
  active_alerts: Alert[]
  total_machines: number
  healthy_count: number
  warning_count: number
  critical_count: number
}

export const SENSOR_LABELS: Record<SensorType, string> = {
  temperature: 'Temperature',
  vibration: 'Vibration',
  pressure: 'Pressure',
  rotation_speed: 'Rotation Speed',
  gas_concentration: 'Gas Level',
  power_consumption: 'Power',
  acoustic_level: 'Noise Level',
  oil_quality: 'Oil Quality',
  flow_rate: 'Flow Rate',
  humidity: 'Humidity'
}

export const SENSOR_ICONS: Record<SensorType, string> = {
  temperature: 'Thermometer',
  vibration: 'Activity',
  pressure: 'Gauge',
  rotation_speed: 'RotateCw',
  gas_concentration: 'Wind',
  power_consumption: 'Zap',
  acoustic_level: 'Volume2',
  oil_quality: 'Droplet',
  flow_rate: 'Waves',
  humidity: 'CloudRain'
}
