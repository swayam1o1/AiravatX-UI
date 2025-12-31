import React, { useEffect, useState } from 'react'
import './Battery.css'

interface BatteryData {
  level: number
  status: string
}

const Battery: React.FC = () => {
  const [battery, setBattery] = useState<BatteryData | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchBattery = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/battery')
        if (!response.ok) {
          throw new Error('Failed to fetch battery data')
        }
        const data = await response.json()
        setBattery(data)
      } catch (err) {
        setError('Unable to load battery data')
      } finally {
        setLoading(false)
      }
    }

    // Initial fetch
    fetchBattery()

    // Auto-refresh every 5 seconds
    const intervalId = setInterval(fetchBattery, 5000)

    // Cleanup interval on component unmount
    return () => clearInterval(intervalId)
  }, [])

  if (loading) {
    return <div className="component-card">Loading battery status...</div>
  }

  if (error) {
    return <div className="component-card error">{error}</div>
  }

  if (!battery) return null

  // Determine battery color based on level
  const getBatteryColor = () => {
    if (battery.level > 60) return '#4ade80' // Green
    if (battery.level > 30) return '#facc15' // Yellow
    return '#ef4444' // Red
  }

  const batteryColor = getBatteryColor()
  const isCharging = battery.status === 'charging'

  return (
    <div className="component-card battery-component">
      <h2>🔋 Battery Status</h2>

      <div className="component-description">
        <div className={`status-indicator ${isCharging ? 'charging' : 'discharging'}`}>
          {battery.status}
        </div>

        <div className="battery-level">{battery.level}%</div>

        <div className="battery-container">
          <div className="battery-bar">
            <div
              className={`battery-fill ${isCharging ? 'pulse' : ''}`}
              style={{
                width: `${battery.level}%`,
                backgroundColor: batteryColor,
              }}
            ></div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Battery
