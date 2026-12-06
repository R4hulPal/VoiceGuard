import React from "react";
import { ShieldCheck, ShieldAlert, Activity } from "lucide-react";

export default function ResultCard({ result }) {
  if (!result) return <section className="result empty"><Activity size={28}/><h2>Detection result</h2><p>Your result appears here after analysis.</p></section>;
  const isReal = result.prediction === "real";
  const Icon = isReal ? ShieldCheck : ShieldAlert;
  return <section className={`result ${isReal ? "real" : "fake"}`}>
    <Icon size={30}/><p className="eyebrow">MODEL PREDICTION</p>
    <h2>{isReal ? "Likely genuine" : "Likely AI-generated / spoofed"}</h2>
    <div className="score">{Number(result.confidence).toFixed(1)}<span>%</span></div>
    <p>Model confidence score</p><small>{result.note}</small>
  </section>;
}
