

import React, { useState, useEffect, useRef } from 'react';
import './TrashCollector.css';

interface TrashLevel {
  capacity_percent: number;
  weight_kg: number;
  is_full: boolean;
}

interface TrashStats {
  total_collected_kg: number;
  empty_count: number;
}

interface TrashStatus {
  level: TrashLevel;
  stats: TrashStats;
  timestamp: number;
  alert_active: boolean;
  alert_message: string | null;
}

const TrashCollector: React.FC = () => {
  const [status, setStatus] = useState<TrashStatus | null>(null);
  const [isConnected, setIsConnected] = useState<boolean>(false);
  const [showConfirm, setShowConfirm] = useState<boolean>(false);
  const wsRef = useRef<WebSocket | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  const API_BASE = 'http://localhost:8000/api';
  const WS_URL = 'ws://localhost:8000/ws/trash';

  useEffect(() => {
    connectWebSocket();
    return () => {
      if (wsRef.current) wsRef.current.close();
    };
  }, []);

  const connectWebSocket = () => {
    try {
      const ws = new WebSocket(WS_URL);
      ws.onopen = () => setIsConnected(true);
      ws.onmessage = (event) => setStatus(JSON.parse(event.data));
      ws.onclose = () => {
        setIsConnected(false);
        setTimeout(connectWebSocket, 3000);
      };
      wsRef.current = ws;
    } catch (error) {
      setIsConnected(false);
    }
  };

  useEffect(() => {
    if (!canvasRef.current || !status) return;
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2;
    const radius = 65;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Background circle
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
    ctx.fillStyle = '#f5f5f5';
    ctx.fill();

    // Progress arc
    const fillAngle = (status.level.capacity_percent / 100) * 2 * Math.PI;
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, -Math.PI / 2, -Math.PI / 2 + fillAngle);
    ctx.lineTo(centerX, centerY);

    let color = '#4CAF50';
    if (status.level.capacity_percent >= 80) color = '#f44336';
    else if (status.level.capacity_percent >= 60) color = '#FF9800';
    ctx.fillStyle = color;
    ctx.fill();

    // Center text
    ctx.fillStyle = '#333';
    ctx.font = 'bold 28px Arial';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(`${status.level.capacity_percent.toFixed(0)}%`, centerX, centerY - 10);
    
    ctx.font = '14px Arial';
    ctx.fillStyle = '#666';
    ctx.fillText(`${status.level.weight_kg.toFixed(1)} kg`, centerX, centerY + 15);
  }, [status]);

  const handleEmptyBin = async () => {
    try {
      const response = await fetch(`${API_BASE}/trash/empty`, { method: 'POST' });
      const data = await response.json();
      if (data.status === 'success') {
        setShowConfirm(false);
      }
    } catch (error) {
      console.error('Empty failed:', error);
    }
  };

  if (!status) {
    return (
      <div className="trash-collector">
        <div className="tc-loading">Loading...</div>
      </div>
    );
  }

  return (
    <div className="trash-collector">
      <div className="tc-header">
        <h2>🗑️ Trash Collector</h2>
      </div>

      <div className="tc-panel-label">LEFT PANEL - BOTTOM</div>

      <p className="tc-description">Displays trash bin capacity and collection status</p>

      {/* Connection Status */}
      {isConnected && (
        <div className="tc-connection-status">
          <span className="status-indicator">● Connected</span>
        </div>
      )}

      {/* Alert */}
      {status.alert_active && status.alert_message && (
        <div className={`tc-alert ${status.level.is_full ? 'alert-critical' : 'alert-warning'}`}>
          <span>{status.level.is_full ? '⚠️' : '⚡'}</span>
          <span>{status.alert_message}</span>
        </div>
      )}

      {/* Gauge */}
      <div className="tc-gauge-container">
        <canvas ref={canvasRef} width={160} height={160} />
        <div className="tc-status-badge">
          {status.level.is_full ? 'FULL' : 'COLLECTING'}
        </div>
      </div>

      {/* Stats */}
      <div className="tc-stats">
        <div className="tc-stat">
          <div className="stat-label">Current Weight</div>
          <div className="stat-value">{status.level.weight_kg.toFixed(2)} kg</div>
        </div>
        <div className="tc-stat">
          <div className="stat-label">Total Collected</div>
          <div className="stat-value">{status.stats.total_collected_kg.toFixed(1)} kg</div>
        </div>
        <div className="tc-stat">
          <div className="stat-label">Times Emptied</div>
          <div className="stat-value">{status.stats.empty_count}</div>
        </div>
      </div>

      {/* Empty Button */}
      <button
        className="tc-empty-btn"
        onClick={() => setShowConfirm(true)}
        disabled={status.level.weight_kg === 0}
      >
        Empty Bin
      </button>

      {/* Confirm Modal */}
      {showConfirm && (
        <div className="tc-modal-overlay" onClick={() => setShowConfirm(false)}>
          <div className="tc-modal" onClick={(e) => e.stopPropagation()}>
            <h3>Empty Bin?</h3>
            <p className="modal-weight">{status.level.weight_kg.toFixed(2)} kg</p>
            <p className="modal-subtitle">This action cannot be undone</p>
            <div className="modal-buttons">
              <button className="modal-btn-yes" onClick={handleEmptyBin}>
                Yes, Empty
              </button>
              <button className="modal-btn-no" onClick={() => setShowConfirm(false)}>
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default TrashCollector;