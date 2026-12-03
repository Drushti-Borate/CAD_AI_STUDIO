import React, { useState, useEffect, useRef } from 'react';
import './index.css';

function App() {
  const [prompt, setPrompt] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [logs, setLogs] = useState('');
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(false);
  const [files, setFiles] = useState([]);
  const logsEndRef = useRef(null);

  const fetchLogs = async () => {
    try {
      const res = await fetch('http://localhost:8000/logs');
      const data = await res.json();
      setLogs(data.logs);
    } catch (err) {
      console.error("Failed to fetch logs");
    }
  };

  useEffect(() => {
    let interval;
    if (isGenerating) {
      interval = setInterval(fetchLogs, 1000);
    }
    return () => clearInterval(interval);
  }, [isGenerating]);

  useEffect(() => {
    logsEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [logs]);

  const handleGenerate = async () => {
    if (!prompt.trim()) return;
    setIsGenerating(true);
    setError(null);
    setSuccess(false);
    setFiles([]);
    setLogs('');

    try {
      const res = await fetch('http://localhost:8000/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt })
      });
      const data = await res.json();
      
      if (!res.ok || !data.success) {
        setError(data.error || 'Generation failed');
      } else {
        setSuccess(true);
        setFiles(data.files || []);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setIsGenerating(false);
      fetchLogs();
    }
  };

  const handleDownload = (filename) => {
    window.open(`http://localhost:8000/download/${filename}`, '_blank');
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1 className="app-title">CAD AI Studio</h1>
        <p className="app-subtitle">Generate 3D models with natural language using Gemini & FreeCAD</p>
      </header>

      <main className="main-content">
        {/* Left Column: Input and 3D Preview */}
        <div className="left-column">
          <div className="panel">
            <h2 className="panel-title">Prompt</h2>
            <div className="prompt-container">
              <textarea
                className="prompt-textarea"
                placeholder="e.g. Create a cylinder of radius 30mm and height 80mm"
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                disabled={isGenerating}
              />
              <button
                onClick={handleGenerate}
                disabled={isGenerating || !prompt.trim()}
                className={`generate-button ${isGenerating || !prompt.trim() ? 'disabled' : 'active'}`}
              >
                {isGenerating ? (
                  <>
                    <svg className="spinner" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                    </svg>
                    Generating...
                  </>
                ) : 'Generate'}
              </button>
            </div>
          </div>

          <div className="panel preview-panel">
            <h2 className="panel-title">3D Preview Placeholder</h2>
            <div className="preview-box">
              <div className="preview-icon">🧊</div>
              <p className="preview-text">Preview will appear here after generation</p>
              {success && (
                <p className="success-text">Model Generated Successfully!</p>
              )}
            </div>
          </div>
        </div>

        {/* Right Column: Logs, Error, and Downloads */}
        <div className="right-column">
          <div className="panel logs-panel">
            <h2 className="panel-title">
              <span className="pulse-dot"></span>
              Live Logs
            </h2>
            <pre className="logs-box">
              {logs ? logs : <span className="logs-empty">No logs yet...</span>}
              <div ref={logsEndRef} />
            </pre>
          </div>

          {error && (
            <div className="error-panel">
              <h2 className="error-title">Error</h2>
              <p className="error-text">{error}</p>
            </div>
          )}

          <div className="panel">
            <h2 className="panel-title">Downloads</h2>
            <div className="download-buttons">
              {['model.FCStd', 'model.STL', 'model.BREP'].map((file) => (
                <button
                  key={file}
                  onClick={() => handleDownload(file)}
                  disabled={!success || !files.includes(file)}
                  className={`download-button ${success && files.includes(file) ? 'active' : 'disabled'}`}
                >
                  <span className="download-text">{file.split('.')[1]} Format</span>
                  <svg xmlns="http://www.w3.org/2000/svg" className="download-icon" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                  </svg>
                </button>
              ))}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
