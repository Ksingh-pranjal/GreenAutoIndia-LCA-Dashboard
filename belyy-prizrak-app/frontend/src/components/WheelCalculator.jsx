import React, { useState } from 'react';
import { Calculator, RefreshCw, AlertTriangle, Download, CheckCircle2, Clock } from 'lucide-react';

const PRESETS = [
  { label: 'Baseline', scrap: 0, primary: 17.06, grid: 0.675 },
  { label: 'Lever 1: Scrap (40%)', scrap: 0.4, primary: 17.06, grid: 0.675 },
  { label: 'Lever 2: Renewable PPA', scrap: 0, primary: 17.06, grid: 0.04 },
  { label: 'Lever 3: Combined low-carbon', scrap: 0.4, primary: 17.06, grid: 0.04 },
  { label: 'Sensitivity: 20% scrap', scrap: 0.2, primary: 17.06, grid: 0.675 },
];

export function ComponentCalculator({ apiUrl, components = [] }) {
  const [selectedComp, setSelectedComp] = useState('wheel');
  const [scrap, setScrap] = useState(0);
  const [primaryEf, setPrimaryEf] = useState(17.06);
  const [gridEf, setGridEf] = useState(0.675);
  const [eolMethod, setEolMethod] = useState('cut_off');
  const [result, setResult] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  const compMeta = components.find((c) => c.id === selectedComp);

  const runWheel = async () => {
    setBusy(true);
    setError('');
    try {
      const r = await fetch(`${apiUrl}/api/calculate/wheel`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          scrap_blend: Number(scrap),
          primary_ef_kg_per_kg: Number(primaryEf),
          grid_ef_kg_per_kwh: Number(gridEf),
          eol_method: eolMethod,
        }),
      });
      const d = await r.json();
      if (!r.ok) throw new Error(d.detail || 'Wheel calculation failed');
      setResult(d);
    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="calc-layout">
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">COMPONENT LCA ENGINE</div>
            <h2>Component footprint & BOM readiness</h2>
            <p>Select an EV component. Only components with a verified BOM and compatible process LCI can compute a complete footprint.</p>
          </div>
        </div>

        <div className="material-tabs" style={{ marginBottom: 16 }}>
          {[
            { id: 'wheel', label: 'Aluminium Alloy Wheels (4 × 10.5 kg)', badge: 'Ready' },
            { id: 'chassis', label: 'EV Chassis Backbone', badge: 'BOM required' },
            { id: 'battery', label: 'EV Battery Pack', badge: 'Partial' },
            { id: 'tyres', label: 'EV Tyres', badge: 'Partial' },
          ].map((c) => (
            <button
              key={c.id}
              className={selectedComp === c.id ? 'material-tab selected' : 'material-tab'}
              onClick={() => { setSelectedComp(c.id); setResult(null); setError(''); }}
            >
              {c.label} <span>{c.badge}</span>
            </button>
          ))}
        </div>

        {selectedComp === 'wheel' ? (
          <>
            <div className="preset-row">
              {PRESETS.map((p) => (
                <button
                  key={p.label}
                  className="btn secondary"
                  style={{ fontSize: 10, padding: '6px 10px' }}
                  onClick={() => { setScrap(p.scrap); setPrimaryEf(p.primary); setGridEf(p.grid); }}
                >
                  {p.label}
                </button>
              ))}
            </div>

            <div className="form-grid" style={{ marginTop: 14 }}>
              <div className="field">
                <label>Secondary scrap blend</label>
                <select value={scrap} onChange={(e) => setScrap(Number(e.target.value))}>
                  <option value={0}>0% Scrap (100% Primary — Baseline)</option>
                  <option value={0.2}>20% Secondary Scrap Blend</option>
                  <option value={0.4}>40% Secondary Scrap Blend (Improved)</option>
                </select>
              </div>
              <div className="field">
                <label>Primary aluminium ingot EF (workbook base)</label>
                <select value={primaryEf} onChange={(e) => setPrimaryEf(Number(e.target.value))}>
                  <option value={17.06}>17.06 kg CO₂e/kg (Hindalco primary; workbook)</option>
                </select>
              </div>
              <div className="field">
                <label>Foundry electricity source</label>
                <select value={gridEf} onChange={(e) => setGridEf(Number(e.target.value))}>
                  <option value={0.675}>0.675 kg CO₂/kWh (CEA v22 FY25-26)</option>
                  <option value={0.04}>0.040 kg CO₂/kWh (Dedicated PPA Renewable)</option>
                </select>
              </div>
              <div className="field">
                <label>End-of-Life allocation method</label>
                <select value={eolMethod} onChange={(e) => setEolMethod(e.target.value)}>
                  <option value="cut_off">Cut-off (100-0 recycled content)</option>
                  <option value="avoided_burden">Avoided Burden (Module D credit)</option>
                </select>
              </div>
            </div>

            <div className="formula-callout">
              <div className="formula-icon"><Calculator size={18} /></div>
              <div>
                <b>Workbook-derived formula (4 rims × 10.5 kg; 8% net foundry loss)</b>
                <span>
                  A1–A5 is calculated for 42 kg finished rim mass and gross ingot input from the workbook. B1–B7 is reported separately as CO₂-only; Module D is separate.
                </span>
              </div>
            </div>

            <button className="btn primary calculate-btn" disabled={busy} onClick={runWheel}>
              {busy ? <RefreshCw className="spin" size={16} /> : <Calculator size={16} />} Calculate Wheel LCA
            </button>
            {error && <div className="error-box"><AlertTriangle size={16} />{error}</div>}
          </>
        ) : (
          <div className="bom-blocked-box">
            <div className="comp-status-top" style={{ marginBottom: 10 }}>
              <b>{compMeta?.name}</b>
              <span className="comp-badge badge-pending"><Clock size={12} /> {compMeta?.status}</span>
            </div>
            <p style={{ fontSize: 11, color: '#56645b', lineHeight: 1.6, margin: '0 0 12px' }}>
              {compMeta?.summary}
            </p>
            <div className="eyebrow" style={{ marginBottom: 8 }}>MISSING INPUTS REQUIRED FOR COMPONENT CALCULATION</div>
            <ul className="missing-list">
              {(compMeta?.missing_requirements || []).map((req, i) => (
                <li key={i}>{req}</li>
              ))}
            </ul>
            <div className="note-box warning">
              <AlertTriangle size={17} />
              <span>
                Per ISO 14040/14044 and challenge rules, this tool does not invent vehicle BOM mass or process energy to produce a synthetic component footprint. Use the Material Factor Calculator mode to evaluate individual per-kg material factors.
              </span>
            </div>
          </div>
        )}
      </section>

      <section className="panel result-panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">COMPONENT RESULT</div>
            <h2>Wheel LCA output</h2>
            <p>Functional unit: 4 finished cast A356.2 alloy rims (10.5 kg each) per reference vehicle.</p>
          </div>
        </div>

        {result ? (
          <>
            <div className="result-highlight">
              <span>CRADLE-TO-GATE (A1–A5)</span>
              <strong>{result.stages.cradle_to_gate_kgco2e.toFixed(4)}</strong>
              <small>kg CO₂e / 4 rims ({result.reduction_vs_baseline_pct >= 0 ? `-${result.reduction_vs_baseline_pct}%` : `+${Math.abs(result.reduction_vs_baseline_pct)}%`} vs workbook base)</small>
            </div>
            <div className="result-breakdown">
              <div><span>A1 · Raw material</span><b>{result.stages.raw_material_kgco2e.toFixed(4)} kg CO₂e</b></div>
              <div><span>A2 · Inbound transport</span><b>{result.stages.inbound_transport_kgco2e.toFixed(4)} kg CO₂e</b></div>
              <div><span>A3 · Foundry processing</span><b>{result.stages.manufacturing_kgco2e.toFixed(4)} kg CO₂e</b></div>
              <div><span>A4 · OEM transport</span><b>{result.stages.oem_transport_kgco2e.toFixed(4)} kg CO₂e</b></div>
              <div><span>A5 · Assembly</span><b>{result.stages.assembly_kgco2e.toFixed(4)} kg CO₂e</b></div>
              <div><span>B1–B7 · Use phase (CO₂-only)</span><b>{result.stages.use_phase_kgco2.toFixed(4)} kg CO₂</b></div>
              <div><span>C1–C4 · End-of-life (cut-off)</span><b>{result.stages.end_of_life_kgco2e.toFixed(4)} kg CO₂e</b></div>
              <div><span>Module D · Separate credit</span><b>{result.stages.module_d_separate_kgco2e===null?'Not requested':`${result.stages.module_d_separate_kgco2e.toFixed(4)} kg CO₂e`}</b></div>
            </div>
            <div className="note-box warning">
              <AlertTriangle size={17} />
              <span>{result.use_phase_note}</span>
            </div>
            <button
              className="btn secondary full"
              style={{ marginTop: 12 }}
              onClick={() => {
                const blob = new Blob([JSON.stringify(result, null, 2)], { type: 'application/json' });
                const a = document.createElement('a');
                a.href = URL.createObjectURL(blob);
                a.download = 'belyy-prizrak-wheel-lca.json';
                a.click();
                URL.revokeObjectURL(a.href);
              }}
            >
              <Download size={16} /> Export wheel LCA record
            </button>
          </>
        ) : (
          <div className="empty-result">
            <div className="empty-result-icon"><CheckCircle2 size={28} /></div>
            <h3>{selectedComp === 'wheel' ? 'Ready to compute Wheel LCA' : 'Component BOM incomplete'}</h3>
            <p>
              {selectedComp === 'wheel'
                ? 'Choose a scenario preset or adjust scrap blend, primary ingot EF, and grid electricity, then click Calculate Wheel LCA.'
                : 'Complete Bill of Materials and process energy data are required before this component footprint can be calculated.'}
            </p>
          </div>
        )}
      </section>
    </div>
  );
}
