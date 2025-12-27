import './RemoteControl.css'

const RemoteControl = () => {
  return (
    <div className="component-card control-component">
      <h2>🎮 Remote Control</h2>
      <div className="component-location">RIGHT PANEL</div>
      <div className="component-description">
        <p>Robot movement controls</p>
        <div className="placeholder-content">
          <div className="control-pad">
            <button className="control-btn up">↑</button>
            <div className="control-row">
              <button className="control-btn left">←</button>
              <button className="control-btn stop">⏹</button>
              <button className="control-btn right">→</button>
            </div>
            <button className="control-btn down">↓</button>
          </div>
          <div className="control-info">
            <p>Use arrow buttons to control robot movement</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default RemoteControl
