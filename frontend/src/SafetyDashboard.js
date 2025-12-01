import React, { useState } from 'react';
import './SafetyDashboard.css';

export default function SafetyDashboard() {
  const [latitude, setLatitude] = useState(12.9716);
  const [longitude, setLongitude] = useState(77.5946);
  const [timeHour, setTimeHour] = useState(new Date().getHours());
  const [riskData, setRiskData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handlePredict = async () => {
    setLoading(true);
    setError(null);
    try {
        const response = await fetch('/api/v1/safety/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          latitude: parseFloat(latitude),
          longitude: parseFloat(longitude),
          time_hour: parseInt(timeHour)
        })
      });
      const data = await response.json();
      setRiskData(data);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  return (
    <div className="dashboard">
      <h1>SHEcurity.AI - Safety Dashboard</h1>
      
      <div className="input-section">
        <input type="number" step="0.0001" placeholder="Latitude" value={latitude} onChange={(e) => setLatitude(e.target.value)} />
        <input type="number" step="0.0001" placeholder="Longitude" value={longitude} onChange={(e) => setLongitude(e.target.value)} />
        <input type="number" min="0" max="23" placeholder="Hour (0-23)" value={timeHour} onChange={(e) => setTimeHour(e.target.value)} />
        <button onClick={handlePredict} disabled={loading}>{loading ? 'Predicting...' : 'Check Safety'}</button>
      </div>

      {error && <p className="error">Error: {error}</p>}

      {riskData && (
        <div className={`result ${riskData.risk_level.toLowerCase()}`}>
          <h2>Risk Level: <span className="risk-badge">{riskData.risk_level}</span></h2>
          <p>Confidence: {riskData.prediction_confidence}</p>
          <p>Tip: {riskData.safety_tip}</p>
          <h3>Safe Routes:</h3>
          <ul>
            {riskData.safe_routes.map((route, idx) => (
              <li key={idx}>{route.name} - {route.reason}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}