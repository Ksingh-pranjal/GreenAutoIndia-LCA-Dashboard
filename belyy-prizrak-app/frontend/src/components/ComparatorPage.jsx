import React, { useEffect, useState } from 'react';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, Legend,
} from 'recharts';
import {
  Plus, Edit3, Trash2, CheckCircle2, AlertTriangle, Clock, Info, RefreshCw, X, ArrowRight, Eye,
} from 'lucide-react';
import { DismissibleModal } from './UiHelpers.jsx';

const PATH_KEYS = ['lowest_impact', 'india_economy', 'custom_a', 'custom_b'];
const PATH_COLORS = {
  lowest_impact: '#34B1AA',
  india_economy: '#3B8FF3',
  custom_a: '#F29F67',
  custom_b: '#1E1E2C',
};

const fmtNum = (v, digits = 2) =>
  v === null || v === undefined ? '—' : Number(v).toLocaleString('en-IN', { maximumFractionDigits: digits });

function StatusBadge({ status, label }) {
  if (status === 'calculated') {
    return <span className="comp-badge badge-verified"><CheckCircle2 size={11} /> {label || 'Calculated'}</span>;
  }
  if (status === 'partial') {
    return <span className="comp-badge badge-partial"><AlertTriangle size={11} /> {label || 'Partial'}</span>;
  }
  return <span className="comp-badge badge-pending"><Clock size={11} /> {label || 'Not configured'}</span>;
}

function defaultConfigFromCatalog(catalog) {
  if (!catalog) return {};
  return {
    wheel: {
      primary_source: catalog.wheel?.primary_source?.[0]?.id || 'hindalco_primary',
      scrap_blend: catalog.wheel?.scrap_blend?.[0]?.id || '0',
      grid_source: catalog.wheel?.grid_source?.[0]?.id || 'cea_v22',
      eol_method: catalog.wheel?.eol_method?.[0]?.id || 'cut_off',
    },
    chassis: {
      steel_route: catalog.chassis?.steel_route?.[0]?.id || 'india_bf_bof_avg',
      grid_source: catalog.chassis?.grid_source?.[0]?.id || 'cea_v22',
    },
    battery: {
      lithium_route: catalog.battery?.lithium_route?.[0]?.id || 'chile_brine',
      graphite_route: catalog.battery?.graphite_route?.[0]?.id || 'greet_global',
      copper_route: catalog.battery?.copper_route?.[0]?.id || 'global_cathode',
      grid_source: catalog.battery?.grid_source?.[0]?.id || 'cea_v22',
    },
    tyres: {
      pathway: catalog.tyres?.pathway?.[0]?.id || 'hybrid_baseline',
    },
  };
}

export function ComparatorPage({ apiUrl }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [customA, setCustomA] = useState(null);
  const [customB, setCustomB] = useState(null);
  const [editingKey, setEditingKey] = useState(null); // 'custom_a' | 'custom_b' | null
  const [draftConfig, setDraftConfig] = useState(null);
  const [draftDirty, setDraftDirty] = useState(false);
  const [saving, setSaving] = useState(false);
  const [inspectKey, setInspectKey] = useState('lowest_impact');
  const [detailModalKey, setDetailModalKey] = useState(null);
  const [reloading, setReloading] = useState(false);

  const loadComparator = async () => {
    setLoading(true);
    setError('');
    try {
      const r = await fetch(`${apiUrl}/api/comparator`);
      const d = await r.json();
      if (!r.ok) throw new Error(d.detail || 'Failed to load comparator data');
      setData(d);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadComparator();
  }, [apiUrl]);

  const handleReloadExcel = async () => {
    setReloading(true);
    try {
      const r = await fetch(`${apiUrl}/api/data/reload`, { method: 'POST' });
      if (!r.ok) throw new Error('Failed to reload Excel workbooks');
      await loadComparator();
    } catch (e) {
      setError(e.message);
    } finally {
      setReloading(false);
    }
  };

  if (loading) {
    return (
      <div className="panel">
        <div className="empty-state">Loading LCA Comparator pathways from workbook datasets…</div>
      </div>
    );
  }

  if (error && !data) {
    return (
      <div className="panel">
        <div className="error-box"><AlertTriangle size={16} /><span>{error}</span></div>
      </div>
    );
  }

  const catalog = data?.catalog || {};
  const pathways = {
    lowest_impact: data?.pathways?.lowest_impact,
    india_economy: data?.pathways?.india_economy,
    custom_a: customA || data?.pathways?.custom_a,
    custom_b: customB || data?.pathways?.custom_b,
  };

  const openModal = (key) => {
    const existing = pathways[key]?.config;
    setDraftConfig(existing ? JSON.parse(JSON.stringify(existing)) : defaultConfigFromCatalog(catalog));
    setDraftDirty(false);
    setEditingKey(key);
  };

  const saveCustomPath = async () => {
    if (!editingKey || !draftConfig) return;
    setSaving(true);
    setError('');
    try {
      const label = editingKey === 'custom_a' ? 'Custom Path A' : 'Custom Path B';
      const r = await fetch(`${apiUrl}/api/comparator/calculate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ pathway_id: editingKey, label, config: draftConfig }),
      });
      const d = await r.json();
      if (!r.ok) throw new Error(d.detail || 'Failed to calculate custom pathway');
      if (editingKey === 'custom_a') setCustomA(d);
      else setCustomB(d);
      setInspectKey(editingKey);
      setEditingKey(null);
    } catch (e) {
      setError(e.message);
    } finally {
      setSaving(false);
    }
  };

  const clearCustomPath = (key) => {
    if (key === 'custom_a') setCustomA(null);
    else setCustomB(null);
    if (inspectKey === key) setInspectKey('lowest_impact');
  };

  const activePathways = PATH_KEYS.map((k) => pathways[k]).filter((p) => p && p.status === 'calculated');

  const combinedChartData = activePathways.map((p) => ({
    name: p.label,
    'Raw Material (A1)': p.combined.stage_breakdown.raw_material_kgco2e,
    'Transport (A2+A4)': roundSum(p.combined.stage_breakdown.inbound_transport_kgco2e, p.combined.stage_breakdown.oem_transport_kgco2e),
    'Manufacturing (A3+A5)': p.combined.stage_breakdown.manufacturing_kgco2e,
    'End-of-Life (C1-C4)': p.combined.stage_breakdown.end_of_life_kgco2e,
  }));

  const componentNames = [
    { id: 'wheel', label: 'Aluminium Alloy Wheel (4 rims)' },
    { id: 'chassis', label: 'EV Structural Backbone' },
    { id: 'battery', label: 'EV Battery Pack (38 kWh LFP)' },
    { id: 'tyres', label: 'EV Tyres (4 × 215/55 R18)' },
  ];

  const lowestGwp = pathways.lowest_impact?.combined?.total_cradle_to_gate_kgco2e;
  const indiaGwp = pathways.india_economy?.combined?.total_cradle_to_gate_kgco2e;
  const inspected = pathways[inspectKey]?.status === 'calculated' ? pathways[inspectKey] : pathways.lowest_impact;

  return (
    <div className="comparator-stack">
      <div className="comparator-toolbar">
        <div className="note-box" style={{ margin: 0, flex: 1 }}>
          <Info size={16} />
          <span>
            Prototype-system comparison across 4 EV component models (Wheels, Structural Backbone, 38 kWh LFP Battery, Tyres).
            Missing data is never treated as zero; incompatible boundaries (e.g. wheel use-phase CO₂-only and Module D) are shown separately.
          </span>
        </div>
        <button className="btn secondary" onClick={handleReloadExcel} disabled={reloading}>
          <RefreshCw size={14} className={reloading ? 'spin' : ''} /> Reload Workbooks
        </button>
      </div>

      {error && <div className="error-box"><AlertTriangle size={16} /><span>{error}</span></div>}

      {/* SECTION B: Four Pathway Cards */}
      <section className="pathway-cards-grid">
        {PATH_KEYS.map((key) => {
          const p = pathways[key];
          const isCustom = key === 'custom_a' || key === 'custom_b';
          const isEmpty = !p || p.status === 'not_configured';
          return (
            <div
              key={key}
              className={`pathway-card ${inspectKey === key && !isEmpty ? 'selected' : ''}`}
              style={{ borderTop: `3px solid ${PATH_COLORS[key]}` }}
            >
              <div className="pathway-card-head">
                <div>
                  <div className="eyebrow">{isCustom ? 'USER-DESIGNED' : 'AUTO-GENERATED'}</div>
                  <h3>{p?.label || (key === 'custom_a' ? 'Custom Path A' : 'Custom Path B')}</h3>
                </div>
                <StatusBadge status={isEmpty ? 'not_configured' : 'calculated'} label={p?.status_label} />
              </div>

              {isEmpty ? (
                <div className="pathway-empty">
                  <b>Design your own pathway</b>
                  <p>Select materials, sourcing and manufacturing options to calculate your custom LCA scenario.</p>
                  <button className="btn primary full" onClick={() => openModal(key)}>
                    <Plus size={15} /> Configure Pathway
                  </button>
                </div>
              ) : (
                <>
                  <div className="pathway-kpi">
                    <strong>{fmtNum(p.combined.total_cradle_to_gate_kgco2e)}</strong>
                    <span>kg CO₂e · Prototype A1–A5 (+Wheel EoL)</span>
                  </div>
                  <div className="pathway-mini-meta">
                    <div><span>Supported components</span><b>{p.combined.supported_components_count} ({p.combined.full_components_count} full, {p.combined.partial_components_count} partial)</b></div>
                    <div><span>Process / CED Energy</span><b>{fmtNum(p.combined.total_energy_mj, 0)} MJ</b></div>
                    <div><span>Freshwater (partial)</span><b>{fmtNum(p.combined.total_water_m3_partial, 3)} m³</b></div>
                  </div>
                  <div className="pathway-card-actions">
                    <button className="btn secondary" style={{ flex: 1 }} onClick={() => { setInspectKey(key); setDetailModalKey(key); }}>
                      <Eye size={13} /> Preview Pathway
                    </button>
                    {isCustom && (
                      <>
                        <button className="btn secondary" onClick={() => openModal(key)} title="Edit pathway">
                          <Edit3 size={13} />
                        </button>
                        <button className="btn secondary" onClick={() => clearCustomPath(key)} title="Clear pathway">
                          <Trash2 size={13} />
                        </button>
                      </>
                    )}
                  </div>
                </>
              )}
            </div>
          );
        })}
      </section>

      {/* SECTION C: Component-Wise Comparison */}
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">LEVEL 1 · COMPONENT-WISE COMPARISON</div>
            <h2>Component impact across all four pathways</h2>
            <p>Each component reports its own verified/partial Cradle-to-Gate GWP (kg CO₂e) and status. Unavailable or unconfigured pathways are never shown as zero.</p>
          </div>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Component</th>
                {PATH_KEYS.map((k) => <th key={k}>{pathways[k]?.label}</th>)}
              </tr>
            </thead>
            <tbody>
              {componentNames.map((comp) => (
                <tr key={comp.id}>
                  <td>
                    <b>{comp.label}</b>
                    <small>{pathways.lowest_impact?.components?.find((c) => c.component_id === comp.id)?.functional_unit}</small>
                  </td>
                  {PATH_KEYS.map((k) => {
                    const p = pathways[k];
                    if (!p || p.status === 'not_configured') {
                      return <td key={k}><span className="cell-missing">Not configured</span></td>;
                    }
                    const c = p.components?.find((x) => x.component_id === comp.id);
                    if (!c || c.cradle_to_gate_kgco2e === null) {
                      return <td key={k}><StatusBadge status="unavailable" label="Unavailable" /></td>;
                    }
                    return (
                      <td key={k}>
                        <div className="cell-val">{fmtNum(c.cradle_to_gate_kgco2e)} <small>kg CO₂e</small></div>
                        <div style={{ marginTop: 4 }}><StatusBadge status={c.status} label={c.status_label} /></div>
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {/* SECTION D: Combined Prototype-System Result */}
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">LEVEL 2 · COMBINED PROTOTYPE-SYSTEM RESULT</div>
            <h2>Lifecycle-stage & component contributions</h2>
            <p>Aggregates the 4 prototype component models (not a complete whole-vehicle LCA). Excludes powertrain motor, glazing, interior trim, and battery polymer/electrolyte BOMs.</p>
          </div>
        </div>
        <div className="chart-wrap" style={{ height: 290 }}>
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={combinedChartData} margin={{ top: 10, right: 20, left: 10, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} unit=" kg" />
              <Tooltip />
              <Legend wrapperStyle={{ fontSize: 11 }} />
              <Bar dataKey="Raw Material (A1)" stackId="a" fill="#1E1E2C" />
              <Bar dataKey="Transport (A2+A4)" stackId="a" fill="#E0B50F" />
              <Bar dataKey="Manufacturing (A3+A5)" stackId="a" fill="#3B8FF3" />
              <Bar dataKey="End-of-Life (C1-C4)" stackId="a" fill="#34B1AA" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </section>

      {/* SECTION E: Multi-Indicator Environmental Comparison */}
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">MULTI-DIMENSIONAL IMPACT ASSESSMENT</div>
            <h2>Environmental indicators beyond carbon</h2>
            <p>Indicators are shown only where supported by the research workbooks. Unsupported categories are explicitly marked "Data unavailable" and never combined into an arbitrary single score.</p>
          </div>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Indicator</th>
                <th>Unit & Coverage</th>
                {PATH_KEYS.map((k) => <th key={k}>{pathways[k]?.label}</th>)}
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><b>Global Warming Potential (GWP)</b><small>Prototype A1–A5 (+Wheel EoL)</small></td>
                <td>kg CO₂e<small>4 / 4 prototype components</small></td>
                {PATH_KEYS.map((k) => {
                  const p = pathways[k];
                  return <td key={k}>{p?.status === 'calculated' ? <b>{fmtNum(p.combined.total_cradle_to_gate_kgco2e)}</b> : <span className="cell-missing">Not configured</span>}</td>;
                })}
              </tr>
              <tr>
                <td><b>Energy Consumption (CED + Process)</b><small>Foundry, Steelmaking, Battery, Tyre Mfg</small></td>
                <td>MJ<small>4 / 4 prototype components (partial)</small></td>
                {PATH_KEYS.map((k) => {
                  const p = pathways[k];
                  return <td key={k}>{p?.status === 'calculated' ? <b>{fmtNum(p.combined.total_energy_mj, 0)}</b> : <span className="cell-missing">Not configured</span>}</td>;
                })}
              </tr>
              <tr>
                <td><b>Freshwater Consumption (Blue Water)</b><small>Lithium Register + Tyre/Chemical LCI</small></td>
                <td>m³<small>Battery (Li) & Tyres only; Wheel/Chassis unavailable</small></td>
                {PATH_KEYS.map((k) => {
                  const p = pathways[k];
                  return <td key={k}>{p?.status === 'calculated' ? <b>{fmtNum(p.combined.total_water_m3_partial, 3)}</b> : <span className="cell-missing">Not configured</span>}</td>;
                })}
              </tr>
              {['Acidification Potential (kg SO₂e)', 'Eutrophication Potential (kg PO₄e)', 'Particulate Matter (kg PM2.5e)', 'Human Toxicity (CTUh)', 'Ecotoxicity (CTUe)'].map((ind) => (
                <tr key={ind}>
                  <td><b>{ind}</b></td>
                  <td>Not reported in current workbooks</td>
                  {PATH_KEYS.map((k) => <td key={k}><span className="cell-missing">Data unavailable</span></td>)}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {/* SECTION F: What Did the Engine Select? */}
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">TRANSPARENCY & TRACEABILITY</div>
            <h2>What did the engine select?</h2>
            <p>Inspect the exact material grades, origins, routes, emission factors, sources, and assumptions for any calculated pathway.</p>
          </div>
          <div className="material-tabs" style={{ borderBottom: 0, paddingBottom: 0 }}>
            {activePathways.map((p) => (
              <button
                key={p.pathway_id}
                className={inspectKey === p.pathway_id ? 'material-tab selected' : 'material-tab'}
                onClick={() => setInspectKey(p.pathway_id)}
              >
                {p.label}
              </button>
            ))}
          </div>
        </div>

        {inspected && (
          <>
            {inspected.selection_rationale && (
              <div className="note-box" style={{ marginTop: 0, marginBottom: 14 }}>
                <Info size={16} />
                <div>
                  <b>Selection Rationale:</b> {inspected.selection_rationale}
                  {inspected.economic_rationale && <div style={{ marginTop: 4 }}><b>Economic Methodology Note:</b> {inspected.economic_rationale}</div>}
                </div>
              </div>
            )}
            <div className="component-status-grid">
              {inspected.components.map((c) => (
                <div key={c.component_id} className="comp-status-card">
                  <div className="comp-status-top">
                    <b>{c.name}</b>
                    <StatusBadge status={c.status} label={c.status_label} />
                  </div>
                  <div className="comp-metric"><b>{fmtNum(c.cradle_to_gate_kgco2e)} kg CO₂e</b> · Energy: {fmtNum(c.indicators?.energy_mj?.value, 0)} MJ</div>
                  {Object.entries(c.selections || {}).map(([sk, sv]) => (
                    <small key={sk}><b>{sk.replace(/_/g, ' ')}:</b> {sv}</small>
                  ))}
                  {c.exclusions?.length > 0 && (
                    <div className="comp-missing"><b>Exclusions:</b> {c.exclusions.join(' ')}</div>
                  )}
                </div>
              ))}
            </div>
            <div className="meta-strip" style={{ marginTop: 14, marginBottom: 0 }}>
              <div><span>CALCULATION ID</span><b>{inspected.traceability?.calculation_id || '—'}</b></div>
              <div><span>SCENARIO ID</span><b>{inspected.traceability?.scenario_id || '—'}</b></div>
              <div><span>TIMESTAMP (UTC)</span><b>{inspected.traceability?.timestamp || '—'}</b></div>
              <div><span>SOURCE WORKBOOKS</span><b>{inspected.traceability?.workbooks?.length || 0} Excel master files</b></div>
            </div>
            {inspected.lifecycle_timeline?.length > 0 && (
              <div style={{ marginTop: 18 }}>
                <div className="eyebrow" style={{ marginBottom: 8 }}>CHRONOLOGICAL LIFECYCLE TIMELINE (10 STAGES)</div>
                <div className="timeline-list">
                  {inspected.lifecycle_timeline.map((st) => (
                    <div key={st.step} className="timeline-item" style={{ borderLeft: '3px solid #3B8FF3', paddingLeft: 12, marginBottom: 10 }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                        <b>{st.step}. {st.stage} ({st.module})</b>
                        <span className={`comp-badge ${st.status === 'Calculated' || st.status === 'Quantified' ? 'badge-verified' : st.status === 'Informational' ? 'badge-partial' : 'badge-pending'}`}>{st.status}</span>
                      </div>
                      <ul style={{ margin: '8px 0 0', paddingLeft: 18, fontSize: 13, color: '#334155', lineHeight: 1.6 }}>
                        {(st.bullets || []).map((b, bi) => (
                          <li key={bi}><b>{b.label}:</b> {b.value}</li>
                        ))}
                        {!st.bullets?.length && (
                          <>
                            <li><b>Process:</b> {st.selected_process}</li>
                            <li><b>Impact:</b> {st.impact === null || st.impact === undefined ? '— (Not quantified)' : `${fmtNum(st.impact)} ${st.unit}`}</li>
                          </>
                        )}
                      </ul>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </>
        )}
      </section>

      {/* SECTION G: Comparison Summary */}
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">DECISION SUPPORT SUMMARY</div>
            <h2>Key trade-offs & data coverage</h2>
          </div>
        </div>
        <div className="mini-list">
          <div className="mini-row">
            <div>
              <b>Lowest-GWP Pathway ({fmtNum(lowestGwp)} kg CO₂e)</b>
              <small>Achieves the lowest prototype Cradle-to-Gate GWP by pairing dedicated Renewable PPA electricity (0.04 kg CO₂e/kWh) with 40% recycled Al scrap, Québec Hydro graphite (1.44), Chile Brine Li₂CO₃ (2.70), EU 37%-recycled copper (1.907), and EAF steel tyre cord.</small>
            </div>
          </div>
          <div className="mini-row">
            <div>
              <b>Best-supported India-oriented pathway ({fmtNum(indiaGwp)} kg CO₂e · +{fmtNum((indiaGwp || 0) - (lowestGwp || 0))} kg CO₂e / +{pathways.india_economy?.india_comparison?.pct_diff_vs_lowest ?? fmtNum(lowestGwp ? (((indiaGwp || 0) - lowestGwp) / lowestGwp) * 100 : 0, 1)}% vs Lowest)</b>
              <small>Prioritizes domestic Indian extraction, smelting, and manufacturing (Vedanta Al, JSW Steel, Dahej Copper, PCBL/NOCIL/JK Tyre) under current Indian CEA v22.0 grid electricity (0.675 kg CO₂/kWh). {pathways.india_economy?.india_comparison?.domestic_sourcing_share_note || ''} Reflects qualitative supply-chain scoring rather than unverified INR cost data.</small>
            </div>
          </div>
          {(customA || customB) && (
            <div className="mini-row">
              <div>
                <b>User-Designed Pathways</b>
                <small>
                  {customA ? `Custom Path A: ${fmtNum(customA.combined.total_cradle_to_gate_kgco2e)} kg CO₂e. ` : ''}
                  {customB ? `Custom Path B: ${fmtNum(customB.combined.total_cradle_to_gate_kgco2e)} kg CO₂e.` : ''}
                </small>
              </div>
            </div>
          )}
        </div>
      </section>

      {/* Preview Pathway Timeline Modal */}
      <DismissibleModal
        open={Boolean(detailModalKey && pathways[detailModalKey]?.status === 'calculated')}
        onClose={() => setDetailModalKey(null)}
        eyebrow="PREVIEW PATHWAY · CHRONOLOGICAL LIFECYCLE TIMELINE"
        title={pathways[detailModalKey]?.label}
        width="min(840px, 100%)"
        closeOnBackdrop={true}
      >
        {detailModalKey && pathways[detailModalKey]?.status === 'calculated' && (
          <>
            <p className="modal-intro">
              Total Cradle-to-Gate: <b>{fmtNum(pathways[detailModalKey].combined?.total_cradle_to_gate_kgco2e)} kg CO₂e</b> · Calculation ID: <code>{pathways[detailModalKey].traceability?.calculation_id || '—'}</code>
            </p>
            {pathways[detailModalKey].selection_rationale && (
              <div className="note-box" style={{ marginBottom: 12 }}>
                <Info size={16} />
                <div>
                  <b>Why Selected:</b> {pathways[detailModalKey].selection_rationale}
                  {pathways[detailModalKey].economic_rationale && <div style={{ marginTop: 4 }}><b>Economic Methodology:</b> {pathways[detailModalKey].economic_rationale}</div>}
                </div>
              </div>
            )}
            {pathways[detailModalKey].india_comparison && (
              <div className="note-box warning" style={{ marginBottom: 12 }}>
                <AlertTriangle size={16} />
                <div>
                  <b>India-Oriented Trade-offs:</b> +{fmtNum(pathways[detailModalKey].india_comparison.co2e_diff_vs_lowest_kg)} kg CO₂e (+{pathways[detailModalKey].india_comparison.pct_diff_vs_lowest}% vs Lowest-GWP). {pathways[detailModalKey].india_comparison.import_dependency} {pathways[detailModalKey].india_comparison.economic_indicators?.import_expenditure_and_cost}
                </div>
              </div>
            )}
            <div className="timeline-list">
              {(pathways[detailModalKey].lifecycle_timeline || []).map((st) => (
                <div key={st.step} className="timeline-item" style={{ borderLeft: '3px solid #3B8FF3', paddingLeft: 12, marginBottom: 14 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                    <b>{st.module} — {st.stage}</b>
                    <span className={`comp-badge ${st.status === 'Calculated' || st.status === 'Quantified' ? 'badge-verified' : st.status === 'Informational' ? 'badge-partial' : 'badge-pending'}`}>{st.status}</span>
                  </div>
                  <ul style={{ margin: '8px 0 0', paddingLeft: 18, fontSize: 13.5, color: '#334155', lineHeight: 1.6 }}>
                    {(st.bullets || []).map((b, bi) => (
                      <li key={bi}><b>{b.label}:</b> {b.value}</li>
                    ))}
                    <li><b>Assumptions &amp; Limitations:</b> {st.assumptions}</li>
                  </ul>
                </div>
              ))}
            </div>
            <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: 12 }}>
              <button type="button" className="btn primary" onClick={() => setDetailModalKey(null)}>Close Preview</button>
            </div>
          </>
        )}
      </DismissibleModal>

      {/* Custom Path Configuration Modal */}
      <DismissibleModal
        open={Boolean(editingKey && draftConfig)}
        onClose={() => { setEditingKey(null); setDraftDirty(false); }}
        eyebrow="CONFIGURE CUSTOM PATHWAY"
        title={editingKey === 'custom_a' ? 'Custom Path A' : 'Custom Path B'}
        width="min(680px, 100%)"
        closeOnBackdrop={true}
        hasUnsavedChanges={draftDirty}
        confirmMessage="You have unsaved pathway selections. Discard changes and close?"
      >
        {editingKey && draftConfig && (
          <>
            <p className="modal-intro">Select options supported by the Excel research workbooks for each component.</p>

            <div className="form-grid" style={{ marginBottom: 16 }}>
              <div className="field">
                <label>Wheel · Primary Al Source</label>
                <select value={draftConfig.wheel?.primary_source || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, wheel: { ...draftConfig.wheel, primary_source: e.target.value } }); }}>
                  {(catalog.wheel?.primary_source || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Wheel · Scrap Blend</label>
                <select value={draftConfig.wheel?.scrap_blend || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, wheel: { ...draftConfig.wheel, scrap_blend: e.target.value } }); }}>
                  {(catalog.wheel?.scrap_blend || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Wheel · Foundry Grid &amp; EoL</label>
                <select value={draftConfig.wheel?.grid_source || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, wheel: { ...draftConfig.wheel, grid_source: e.target.value } }); }}>
                  {(catalog.wheel?.grid_source || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Wheel · EoL Allocation</label>
                <select value={draftConfig.wheel?.eol_method || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, wheel: { ...draftConfig.wheel, eol_method: e.target.value } }); }}>
                  {(catalog.wheel?.eol_method || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>

              <div className="field">
                <label>Structural Backbone · Steel Production Route</label>
                <select value={draftConfig.chassis?.steel_route || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, chassis: { ...draftConfig.chassis, steel_route: e.target.value } }); }}>
                  {(catalog.chassis?.steel_route || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Structural Backbone · Stamping Electricity</label>
                <select value={draftConfig.chassis?.grid_source || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, chassis: { ...draftConfig.chassis, grid_source: e.target.value } }); }}>
                  {(catalog.chassis?.grid_source || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>

              <div className="field">
                <label>Battery · Lithium Route (38 kWh LFP)</label>
                <select value={draftConfig.battery?.lithium_route || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, battery: { ...draftConfig.battery, lithium_route: e.target.value } }); }}>
                  {(catalog.battery?.lithium_route || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Battery · Graphite Anode Route</label>
                <select value={draftConfig.battery?.graphite_route || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, battery: { ...draftConfig.battery, graphite_route: e.target.value } }); }}>
                  {(catalog.battery?.graphite_route || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Battery · Copper Route</label>
                <select value={draftConfig.battery?.copper_route || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, battery: { ...draftConfig.battery, copper_route: e.target.value } }); }}>
                  {(catalog.battery?.copper_route || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
              <div className="field">
                <label>Battery · Cell Assembly Grid</label>
                <select value={draftConfig.battery?.grid_source || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, battery: { ...draftConfig.battery, grid_source: e.target.value } }); }}>
                  {(catalog.battery?.grid_source || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>

              <div className="field full-field">
                <label>EV Tyres · Supply Chain Pathway (4 × 11.0 kg)</label>
                <select value={draftConfig.tyres?.pathway || ''} onChange={(e) => { setDraftDirty(true); setDraftConfig({ ...draftConfig, tyres: { pathway: e.target.value } }); }}>
                  {(catalog.tyres?.pathway || []).map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
                </select>
              </div>
            </div>

            <div style={{ display: 'flex', gap: 10 }}>
              <button
                type="button"
                className="btn secondary"
                style={{ flex: 1 }}
                onClick={() => {
                  if (draftDirty && !window.confirm('You have unsaved pathway selections. Discard changes and close?')) return;
                  setEditingKey(null);
                  setDraftDirty(false);
                }}
              >
                Cancel
              </button>
              <button type="button" className="btn primary" style={{ flex: 2 }} onClick={() => { setDraftDirty(false); saveCustomPath(); }} disabled={saving}>
                {saving ? <RefreshCw size={14} className="spin" /> : <ArrowRight size={14} />} Calculate &amp; Add to Comparison
              </button>
            </div>
          </>
        )}
      </DismissibleModal>
    </div>
  );
}

function roundSum(a, b) {
  return Math.round(((a || 0) + (b || 0)) * 100) / 100;
}
