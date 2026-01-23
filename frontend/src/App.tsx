import { useEffect } from 'react'
import { Header } from './components/layout/Header'
import { Dashboard } from './components/dashboard/Dashboard'
import { useWebSocket } from './hooks/useWebSocket'

function App() {
  const { isConnected } = useWebSocket()

  useEffect(() => {
    document.title = isConnected 
      ? 'PredictiveMaint AI - Connected' 
      : 'PredictiveMaint AI - Connecting...'
  }, [isConnected])

  return (
    <div className="min-h-screen bg-background">
      <Header />
      <main>
        <Dashboard />
      </main>
      <footer className="border-t border-border py-4 px-6 text-center text-sm text-gray-400">
        PredictiveMaint AI - Industrial Monitoring Dashboard | Real-time Predictive Maintenance
      </footer>
    </div>
  )
}

export default App
