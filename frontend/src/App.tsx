import './App.css'
import Battery from './components/Battery/Battery'
import TrashCollector from './components/TrashCollector/TrashCollector'
import RemoteControl from './components/RemoteControl/RemoteControl'
import MapViewer from './components/MapViewer/MapViewer'

function App() {
  return (
    <div className="app">
      <header className="app-header">
        <h1>🤖 AiravatX Robot Monitor</h1>
      </header>
      
      <div className="main-layout">
        <div className="left-panel">
          <Battery />
          <TrashCollector />
        </div>
        
        <div className="center-panel">
          <MapViewer />
        </div>
        
        <div className="right-panel">
          <RemoteControl />
        </div>
      </div>
    </div>
  )
}

export default App
