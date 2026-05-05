import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [history, setHistory] = useState([]);
  const [status, setStatus] = useState('connecting');

  // Fetch ROI History
  const fetchHistory = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/roi/history');
      if (response.ok) {
        const data = await response.json();
        setHistory(data);
        setStatus('online');
      }
    } catch (error) {
      console.error('Failed to fetch history:', error);
      setStatus('offline');
    }
  };

  useEffect(() => {
    const interval = setInterval(fetchHistory, 1000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="container">
      <header>
        <h1>VisionTrack <span className="status-badge" data-status={status}>{status}</span></h1>
      </header>

      <main className="dashboard-grid">
        <section className="video-section glass-panel">
          <div className="video-container">
            <img 
              src="http://localhost:8000/api/v1/video/stream" 
              alt="Live Feed" 
              className="live-stream"
              onError={(e) => { e.target.src = 'https://placehold.co/640x480/0f172a/94a3b8?text=Waiting+for+Feed...'; }}
            />
            <div className="video-overlay">
              <div className="live-indicator">LIVE</div>
            </div>
          </div>
        </section>

        <section className="stats-section glass-panel">
          <h2>Detection History</h2>
          <div className="history-list">
            {history.map((item) => (
              <div key={item.id} className="history-item">
                <div className="item-time">{new Date(item.timestamp).toLocaleTimeString()}</div>
                <div className="item-coords">
                  ROI: {item.x.toFixed(2)}, {item.y.toFixed(2)} | Dim: {item.w.toFixed(2)}x{item.h.toFixed(2)}
                </div>
              </div>
            ))}
            {history.length === 0 && <p className="empty-msg">No detections logged yet.</p>}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
