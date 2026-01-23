import { create } from 'zustand'
import { MachineStatus, Alert, PredictionResult } from '../types'

interface SensorState {
  machines: MachineStatus[]
  alerts: Alert[]
  predictions: PredictionResult[]
  isConnected: boolean
  lastUpdate: string | null
  
  setMachines: (machines: MachineStatus[]) => void
  setAlerts: (alerts: Alert[]) => void
  setPredictions: (predictions: PredictionResult[]) => void
  setConnected: (connected: boolean) => void
  updateFromSocket: (data: { 
    machines: MachineStatus[]
    alerts: Alert[]
    predictions: PredictionResult[]
  }) => void
}

export const useSensorStore = create<SensorState>((set) => ({
  machines: [],
  alerts: [],
  predictions: [],
  isConnected: false,
  lastUpdate: null,

  setMachines: (machines) => set({ machines }),
  setAlerts: (alerts) => set({ alerts }),
  setPredictions: (predictions) => set({ predictions }),
  setConnected: (isConnected) => set({ isConnected }),
  
  updateFromSocket: (data) => set({
    machines: data.machines,
    alerts: data.alerts,
    predictions: data.predictions,
    lastUpdate: new Date().toISOString()
  })
}))
