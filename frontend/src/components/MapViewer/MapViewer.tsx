import './MapViewer.css'

const MapViewer = () => {
  return (
    <div className="component-card map-component">
      <h2>🗺️ 2D LiDAR Map</h2>
      <div className="component-location">CENTER PANEL (Main Area)</div>
      <div className="component-description">
        <p>Displays area mapped using 2D LiDAR</p>
        <div className="placeholder-content map-placeholder">
          <div className="map-grid">
            <div className="robot-position">🤖</div>
            <div className="map-overlay">
              <p>Interactive Map Area</p>
              <p className="map-info">Real-time robot position and environment mapping</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default MapViewer
