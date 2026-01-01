

import React, { useState, useEffect, useRef } from 'react';
import './RemoteControl.css';

interface RobotPose {
  x: number;
  y: number;
  theta: number;
}

interface Velocity {
  linear: number;
  angular: number;
}

interface RobotStatus {
  pose: RobotPose;
  velocity: Velocity;
  current_command: string;
  connection_status: string;
  timestamp: number;
  battery_level: number;
}

const RemoteControl: React.FC = () => {
  const [status, setStatus] = useState<RobotStatus | null>(null);
  const [speed, setSpeed] = useState<number>(0.5);
  const [isConnected, setIsConnected] = useState<boolean>(false);
  const wsRef = useRef<WebSocket | null>(null);

  const API_BASE = 'http://localhost:8000/api';
  const WS_URL = 'ws://localhost:8000/ws/control';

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

  const sendCommand = async (command: string) => {
    try {
      await fetch(`${API_BASE}/control/move`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ command, speed }),
      });
      if (wsRef.current?.readyState === WebSocket.OPEN) {
        wsRef.current.send(JSON.stringify({ command, speed }));
      }
    } catch (error) {
      console.error('Command failed:', error);
    }
  };

  const handleEmergencyStop = async () => {
    try {
      await fetch(`${API_BASE}/control/emergency_stop`, { method: 'POST' });
      sendCommand('stop');
    } catch (error) {
      console.error('Emergency stop failed:', error);
    }
  };

  return (
    <div className="remote-control">
      <div className="rc-header">
        <h2>🎮 Remote Control</h2>
      </div>

      <div className="rc-panel-label">RIGHT PANEL</div>

      <p className="rc-description">Control robot movement</p>

      {/* Connection Status */}
      {isConnected && (
        <div className="rc-connection-status">
          <span className="status-indicator">● Connected</span>
        </div>
      )}

      {/* Position Display */}
      <div className="rc-info-box">
        <div className="info-label">Position</div>
        <div className="info-value">
          X: {status?.pose.x.toFixed(2) || '0.00'}m, Y: {status?.pose.y.toFixed(2) || '0.00'}m
        </div>
      </div>

      {/* Speed Display */}
      <div className="rc-info-box">
        <div className="info-label">Speed</div>
        <div className="info-value">{status?.velocity.linear.toFixed(2) || '0.00'} m/s</div>
      </div>

      {/* D-Pad */}
      <div className="rc-dpad-container">
        <div className="rc-dpad">
          <button
            className="dpad-btn up"
            onMouseDown={() => sendCommand('forward')}
            onMouseUp={() => sendCommand('stop')}
            onTouchStart={() => sendCommand('forward')}
            onTouchEnd={() => sendCommand('stop')}
          >
            ▲
          </button>
          <button
            className="dpad-btn left"
            onMouseDown={() => sendCommand('left')}
            onMouseUp={() => sendCommand('stop')}
            onTouchStart={() => sendCommand('left')}
            onTouchEnd={() => sendCommand('stop')}
          >
            ◄
          </button>
          <button className="dpad-btn center" onClick={() => sendCommand('stop')}>
            ●
          </button>
          <button
            className="dpad-btn right"
            onMouseDown={() => sendCommand('right')}
            onMouseUp={() => sendCommand('stop')}
            onTouchStart={() => sendCommand('right')}
            onTouchEnd={() => sendCommand('stop')}
          >
            ►
          </button>
          <button
            className="dpad-btn down"
            onMouseDown={() => sendCommand('backward')}
            onMouseUp={() => sendCommand('stop')}
            onTouchStart={() => sendCommand('backward')}
            onTouchEnd={() => sendCommand('stop')}
          >
            ▼
          </button>
        </div>
      </div>

      {/* Speed Control */}
      <div className="rc-speed-control">
        <div className="speed-header">
          <span>Speed: {(speed * 100).toFixed(0)}%</span>
        </div>
        <input
          type="range"
          min="0"
          max="1"
          step="0.1"
          value={speed}
          onChange={(e) => setSpeed(parseFloat(e.target.value))}
          className="speed-slider"
        />
        <div className="speed-labels">
          <span>Slow</span>
          <span>Fast</span>
        </div>
      </div>

      {/* Emergency Stop */}
      <button className="rc-emergency-btn" onClick={handleEmergencyStop}>
        ⚠️ EMERGENCY STOP
      </button>
    </div>
  );
};

export default RemoteControl;