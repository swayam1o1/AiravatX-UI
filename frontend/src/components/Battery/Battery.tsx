import './Battery.css'

const Battery = () => {
  return (
    <div className="component-card battery-component">
      <h2>🔋 Battery Status</h2>
      <div className="component-location">LEFT PANEL - TOP</div>
      <div className="component-description">
        <p>Displays battery percentage remaining</p>
        <div className="placeholder-content">
          <div className="battery-level">85%</div>
          <div className="battery-bar">
            <div className="battery-fill" style={{width: '85%'}}></div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Battery
