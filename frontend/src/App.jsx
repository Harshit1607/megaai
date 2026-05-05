import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [health, setHealth] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch('http://localhost:8000/health')
      .then(res => res.json())
      .then(data => {
        setHealth(data)
        setLoading(false)
      })
      .catch(err => {
        console.error(err)
        setLoading(false)
      })
  }, [])

  return (
    <div className="container">
      <h1>VisionTrack Dashboard</h1>
      <div className="card">
        <h2>Backend Status</h2>
        {loading ? (
          <p>Checking...</p>
        ) : health ? (
          <p className="status-ok">✅ {health.status} ({health.service})</p>
        ) : (
          <p className="status-error">❌ Connection Failed</p>
        )}
      </div>
    </div>
  )
}

export default App
