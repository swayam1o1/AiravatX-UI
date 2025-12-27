import './TrashCollector.css'

const TrashCollector = () => {
  return (
    <div className="component-card trash-component">
      <h2>🗑️ Trash Collected</h2>
      <div className="component-location">LEFT PANEL - BOTTOM</div>
      <div className="component-description">
        <p>Shows trash collection percentage</p>
        <div className="placeholder-content">
          <div className="trash-level">62%</div>
          <div className="trash-bar">
            <div className="trash-fill" style={{width: '62%'}}></div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default TrashCollector
