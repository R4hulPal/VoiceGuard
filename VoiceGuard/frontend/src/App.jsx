import React from "react";
import { useEffect, useState } from "react";
import { AudioLines, UploadCloud, Shield, RefreshCw, FileAudio } from "lucide-react";
import ResultCard from "./components/ResultCard";
const API = "http://127.0.0.1:8000";

export default function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [health, setHealth] = useState(null);

  async function refresh() {
    try {
      const [h, r] = await Promise.all([fetch(`${API}/health`), fetch(`${API}/api/history`)]);
      if (h.ok) setHealth(await h.json());
      if (r.ok) setHistory(await r.json());
    } catch { setHealth(null); }
  }
  useEffect(() => { refresh(); }, []);

  async function analyse() {
    if (!file) { setError("Choose an audio file first."); return; }
    setLoading(true); setError(""); setResult(null);
    try {
      const form = new FormData(); form.append("file", file);
      const response = await fetch(`${API}/api/detect`, { method: "POST", body: form });
      const body = await response.json();
      if (!response.ok) throw new Error(body.detail || "Detection failed.");
      setResult(body); await refresh();
    } catch (e) { setError(e.message || "Cannot reach the backend. Is FastAPI running?"); }
    finally { setLoading(false); }
  }

  return <main className="page">
    <nav className="nav"><div className="brand"><span className="brand-icon"><AudioLines/></span> VOICEGUARD</div><div className="nav-tag"><span className="dot"/> AUDIO AUTHENTICITY PROTOTYPE</div></nav>
    <section className="hero"><div className="eyebrow"><Shield size={15}/> AI-POWERED AUDIO CHECK</div>
      <h1>Can you trust<br/><span>the voice?</span></h1>
      <p className="intro">Upload a voice recording to check whether the baseline machine-learning model considers it genuine or potentially AI-generated.</p>
      <div className={`status ${health?.model_ready ? "online" : "waiting"}`}><span className="dot"/>{health?.model_ready ? "Detection model ready" : "Model not trained yet"}</div>
    </section>
    <section className="workspace">
      <div className="upload-panel panel"><div className="panel-heading"><div><span className="step">01 / INPUT</span><h2>Upload audio</h2></div><UploadCloud/></div>
        <label className="dropzone"><input type="file" accept=".wav,.mp3,.ogg,.flac,.m4a,audio/*" onChange={e=>{setFile(e.target.files?.[0]||null);setError("");setResult(null);}}/>
          <FileAudio size={32}/><strong>{file ? file.name : "Choose an audio recording"}</strong><span>{file ? `${(file.size/1048576).toFixed(2)} MB` : "WAV recommended · Max 15 MB"}</span><em>Browse files</em>
        </label>
        <button className="analyse" onClick={analyse} disabled={loading || !health?.model_ready}>{loading ? "Analysing..." : "Analyse voice"} <span>→</span></button>
        {!health?.model_ready && <p className="hint">Add labelled samples and train the model using README instructions before detection.</p>}
        {error && <p className="error">{error}</p>}
      </div>
      <ResultCard result={result}/>
    </section>
    <section className="history panel"><div className="panel-heading"><div><span className="step">02 / ACTIVITY</span><h2>Recent detections</h2></div><button className="refresh" onClick={refresh} aria-label="Refresh history"><RefreshCw size={17}/></button></div>
      {history.length===0 ? <p className="muted">No detection history yet. Analyses will appear here.</p> :
        <div className="history-list">{history.map(item=><div className="history-row" key={item.id}>
          <div><strong>{item.filename}</strong><small>{new Date(item.created_at+"Z").toLocaleString()}</small></div>
          <span className={`pill ${item.prediction==="real"?"real-pill":"fake-pill"}`}>{item.prediction}</span><b>{Number(item.confidence).toFixed(1)}%</b>
        </div>)}</div>}
    </section>
    <footer><p><strong>Research prototype notice:</strong> This baseline model depends on its training data. Its prediction is not forensic proof, identity verification or a guarantee against voice-cloning attacks.</p><span>VOICEGUARD · STUDENT PROJECT</span></footer>
  </main>;
}
