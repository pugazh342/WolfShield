import { useEffect, useState } from 'react';
import axios from 'axios';
import { Shield, AlertTriangle, Activity, Database, Server, Lock } from 'lucide-react';

function App() {
  const [logs, setLogs] = useState({ total_events: 0, logs: [] });
  const [alerts, setAlerts] = useState({ threat_level: "LOW", alerts: [] });

  // Fetch Logs & Alerts
  const fetchData = async () => {
    try {
      const logRes = await axios.get('http://127.0.0.1:8000/api/logs');
      setLogs(logRes.data);

      const alertRes = await axios.get('http://127.0.0.1:8000/api/alerts');
      setAlerts(alertRes.data);
    } catch (error) {
      console.error("Error fetching data:", error);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 2000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen p-6 bg-cyber-black text-gray-200 font-mono">
      
      {/* Header */}
      <header className="flex items-center justify-between mb-8 pb-4 border-b border-gray-800">
        <div className="flex items-center gap-3">
          <Shield className={`w-10 h-10 ${alerts.threat_level === 'HIGH' ? 'text-red-500 animate-pulse' : 'text-neon-blue'}`} />
          <div>
            <h1 className="text-2xl font-bold tracking-wider text-white">WOLFSHIELD</h1>
            <p className="text-xs text-gray-400">DEFENSIVE SECURITY MONITOR</p>
          </div>
        </div>
        <div className="flex gap-4">
          <div className="px-3 py-1 bg-green-900/20 text-green-400 border border-green-900 rounded flex items-center gap-2 text-sm">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-green-500"></span>
            </span>
            SYSTEM ONLINE
          </div>
        </div>
      </header>

      {/* Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="card border-l-4 border-neon-blue">
          <div>
            <p className="text-gray-400 text-sm">Total Events</p>
            <h2 className="text-3xl font-bold text-white mt-1">{logs.total_events}</h2>
          </div>
        </div>

        {/* DYNAMIC THREAT LEVEL */}
        <div className={`card border-l-4 ${alerts.threat_level === 'HIGH' ? 'border-red-600 bg-red-900/10' : 'border-neon-green'}`}>
          <div>
            <p className="text-gray-400 text-sm">Threat Level</p>
            <h2 className={`text-3xl font-bold mt-1 ${alerts.threat_level === 'HIGH' ? 'text-red-500' : 'text-neon-green'}`}>
              {alerts.threat_level}
            </h2>
          </div>
        </div>

        <div className="card border-l-4 border-purple-500">
           <div>
            <p className="text-gray-400 text-sm">Active Agents</p>
            <h2 className="text-3xl font-bold text-white mt-1">1</h2>
           </div>
        </div>
        <div className="card border-l-4 border-green-500">
           <div>
            <p className="text-gray-400 text-sm">Net Status</p>
            <h2 className="text-3xl font-bold text-white mt-1">ACTIVE</h2>
           </div>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        {/* LOGS WINDOW */}
        <div className="lg:col-span-2 card">
          <h3 className="text-xl font-bold mb-4 flex items-center gap-2 text-neon-blue">
            <Activity size={20} /> Live Security Events
          </h3>
          <div className="h-[400px] overflow-y-auto bg-black/30 rounded border border-gray-800 p-2 text-sm">
            {logs.logs.map((log) => (
              <div key={log.id} className="border-b border-gray-800 py-2 px-2 hover:bg-white/5 flex gap-3">
                <span className="text-gray-500 text-xs min-w-[140px]">{log.time_generated.split('T')[1]?.split('.')[0]}</span> 
                {log.event_id === 4672 || log.event_id === 9999 ? (
                   <span className="text-neon-blue font-bold text-xs">[NET]</span> 
                ) : (
                   <span className="text-gray-400 text-xs">[SYS]</span> 
                )}
                <span className="text-gray-300 truncate w-full">{log.message}</span>
              </div>
            ))}
          </div>
        </div>

        {/* ALERTS WINDOW */}
        <div className="card">
          <h3 className="text-xl font-bold mb-4 flex items-center gap-2 text-neon-red">
            <AlertTriangle size={20} /> Active Alerts
          </h3>
          <div className="space-y-3">
             {alerts.alerts.length === 0 ? (
                <div className="p-3 bg-green-900/20 border border-green-900/50 rounded text-center">
                  <h4 className="font-bold text-green-400 text-sm">SYSTEM SECURE</h4>
                  <p className="text-xs text-gray-500 mt-1">No active threats detected.</p>
                </div>
             ) : (
                alerts.alerts.map((alert) => (
                  <div key={alert.id} className="p-3 bg-red-900/20 border border-red-500/50 rounded animate-pulse">
                    <div className="flex items-center gap-2 mb-1">
                      <Lock size={14} className="text-red-500"/>
                      <h4 className="font-bold text-red-400 text-sm">{alert.rule_name}</h4>
                    </div>
                    <p className="text-xs text-gray-300">{alert.description}</p>
                    <p className="text-xs text-red-400 mt-2 text-right">{alert.timestamp}</p>
                  </div>
                ))
             )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default App