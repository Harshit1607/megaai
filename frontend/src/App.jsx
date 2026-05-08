import React, { useState, useEffect, useRef } from 'react';
import './App.css';

function App() {
  const [history, setHistory] = useState([]);
  const [status, setStatus] = useState('connecting');
  const [cameraError, setCameraError] = useState(null);
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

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

  // Start webcam and send frames to backend
  useEffect(() => {
    let stream = null;
    const startWebcam = async () => {
      try {
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
          throw new Error("Webcam API not supported in this browser or context (must use localhost or HTTPS).");
        }
        stream = await navigator.mediaDevices.getUserMedia({ video: true });
        if (videoRef.current) {
          videoRef.current.srcObject = stream;
        }
        setCameraError(null);
      } catch (err) {
        console.error("Error accessing webcam: ", err);
        setCameraError(err.message || "Could not access webcam. Please check permissions or connect a camera.");
      }
    };
    startWebcam();
    
    return () => {
      if (stream) stream.getTracks().forEach(track => track.stop());
    };
  }, []);

  useEffect(() => {
    const sendFrame = async () => {
      if (videoRef.current && canvasRef.current && videoRef.current.readyState === 4) {
        const canvas = canvasRef.current;
        const video = videoRef.current;
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        canvas.getContext('2d').drawImage(video, 0, 0);
        
        canvas.toBlob(async (blob) => {
          if (blob) {
            const formData = new FormData();
            formData.append('file', blob, 'frame.jpg');
            try {
              await fetch('http://localhost:8000/api/v1/video/feed', {
                method: 'POST',
                body: formData,
              });
            } catch (err) {
              console.error("Failed to send frame", err);
            }
          }
        }, 'image/jpeg', 0.8);
      }
    };

    const interval = setInterval(sendFrame, 150); // ~6.6 FPS
    return () => clearInterval(interval);
  }, []);

  const sendDummyFrame = async () => {
    if (!canvasRef.current) return;
    const canvas = canvasRef.current;
    canvas.width = 640;
    canvas.height = 480;
    const ctx = canvas.getContext('2d');
    
    // Draw dummy face
    ctx.fillStyle = '#496d89';
    ctx.fillRect(0, 0, 640, 480);
    ctx.fillStyle = '#ffcc99';
    ctx.beginPath();
    ctx.ellipse(300, 225, 100, 125, 0, 0, 2 * Math.PI);
    ctx.fill();
    ctx.fillStyle = '#000000';
    ctx.beginPath();
    ctx.ellipse(270, 170, 20, 20, 0, 0, 2 * Math.PI);
    ctx.fill();
    ctx.beginPath();
    ctx.ellipse(330, 170, 20, 20, 0, 0, 2 * Math.PI);
    ctx.fill();
    ctx.fillStyle = '#ff0000';
    ctx.fillRect(270, 270, 60, 20);

    canvas.toBlob(async (blob) => {
      if (blob) {
        const formData = new FormData();
        formData.append('file', blob, 'frame.jpg');
        try {
          await fetch('http://localhost:8000/api/v1/video/feed', {
            method: 'POST',
            body: formData,
          });
        } catch (err) {
          console.error("Failed to send dummy frame", err);
        }
      }
    }, 'image/jpeg', 0.8);
  };

  return (
    <div className="container">
      <header>
        <h1>VisionTrack <span className="status-badge" data-status={status}>{status}</span></h1>
      </header>

      <main className="dashboard-grid">
        <section className="video-section glass-panel">
          <div className="video-container" style={{ position: 'relative' }}>
            {/* Hidden elements for capturing webcam - using opacity instead of display:none to prevent browser from pausing video playback */}
            <video ref={videoRef} autoPlay playsInline muted style={{ position: 'absolute', opacity: 0, pointerEvents: 'none', width: '1px', height: '1px' }} />
            <canvas ref={canvasRef} style={{ position: 'absolute', opacity: 0, pointerEvents: 'none', width: '1px', height: '1px' }} />
            
            {cameraError && (
              <div style={{ position: 'absolute', top: 0, left: 0, right: 0, background: 'rgba(220, 38, 38, 0.9)', color: 'white', padding: '10px', zIndex: 10, textAlign: 'center', borderRadius: '16px 16px 0 0' }}>
                <p><strong>Camera Error:</strong> {cameraError}</p>
                <button onClick={sendDummyFrame} style={{ marginTop: '10px', padding: '8px 16px', background: 'white', color: 'red', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
                  Send Test Frame
                </button>
              </div>
            )}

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
