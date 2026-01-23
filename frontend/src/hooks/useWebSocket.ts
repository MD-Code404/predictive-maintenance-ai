import { useEffect } from 'react'
import { socketService } from '../lib/socket'
import { useSensorStore } from '../stores/sensorStore'

export function useWebSocket() {
  const { updateFromSocket, setConnected } = useSensorStore()

  useEffect(() => {
    socketService.connect()
    setConnected(true)

    const unsubDashboard = socketService.on('dashboard_update', (data) => {
      updateFromSocket(data as Parameters<typeof updateFromSocket>[0])
    })

    const unsubCritical = socketService.on('critical_alert', (alert) => {
      console.warn('CRITICAL ALERT:', alert)
      if ('Notification' in window && Notification.permission === 'granted') {
        new Notification('CRITICAL ALERT', {
          body: (alert as { message: string }).message,
          icon: '/favicon.svg'
        })
      }
    })

    const unsubConnect = socketService.on('connection_status', () => {
      setConnected(true)
      socketService.requestData()
    })

    if ('Notification' in window && Notification.permission === 'default') {
      Notification.requestPermission()
    }

    return () => {
      unsubDashboard()
      unsubCritical()
      unsubConnect()
      socketService.disconnect()
      setConnected(false)
    }
  }, [updateFromSocket, setConnected])

  return {
    isConnected: useSensorStore(state => state.isConnected),
    requestData: () => socketService.requestData(),
    injectAnomaly: (machineId: string, sensorType: string) => 
      socketService.injectAnomaly(machineId, sensorType)
  }
}
