import React from 'react';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid,
  Legend, Cell, PieChart, Pie, ComposedChart,
} from 'recharts';
import { ArrowRight, Info, AlertTriangle } from 'lucide-react';

const PALETTE = {
  orange: '#F29F67',
  navy: '#1E1E2C',
  blue: '#3B8FF3',
  teal: '#34B1AA',
  yellow: '#E0B50F',
};

const SERIES_COLORS = [PALETTE.blue, PALETTE.teal, PALETTE.orange, PALETTE.yellow, PALETTE.navy];
const ELEMENT_COLORS = ['#1E1E2C', '#3B8FF3', '#34B1AA', '#F29F67', '#E0B50F', '#8AB8F4', '#F2C4A7'];

function safeNum(v, digits = 2) {
  const n = Number(v);
  return Number.isFinite(n) ? n.toFixed(digits) : '—';
}

function WheelTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  const row = payload[0]?.payload || {};
  return (
    <div className="custom-tooltip">
      <b>{row.scenario || label}</b>
      <div className="tt-row">
        <span>Cradle-to-Gate GHG:</span>
        <strong>{safeNum(row.cradle_to_gate_ghg_kgco2e)} kg CO₂e / 4 rims</strong>
      </div>
      <div className="tt-row">
        <span>Embodied Energy:</span>
        <strong>{row.cradle_to_gate_energy_mj == null ? 'Not reported' : `${safeNum(row.cradle_to_gate_energy_mj, 1)} MJ`}</strong>
      </div>
      <div className="tt-row">
        <span>Reduction vs Baseline:</span>
        <strong>{row.reduction_pct == null ? '—' : `${safeNum(row.reduction_pct)}%`}</strong>
      </div>
    </div>
  );
}

export function OverviewVisualizations({ overview, materials = [], onNavigate, onSelectMaterial }) {
  if (!overview) {
    return (
      <div className="panel">
        <div className="empty-state">Overview analytics are unavailable. Check backend connectivity or reload.</div>
      </div>
    );
  }

  const {
    wheel_lca = {},
    benchmark_factors = [],
    material_composition = null,
  } = overview;

  const benchmarkGroups = Object.values((benchmark_factors || []).reduce((acc, row) => {
    const key = `${row.unit}||${row.gwp_basis}`;
    (acc[key] ??= { unit: row.unit, basis: row.gwp_basis, rows: [] }).rows.push(row);
    return acc;
  }, {})).sort((a, b) => b.rows.length - a.rows.length);

  const benchmarkGroup = benchmarkGroups[0];
  const benchmarkRows = benchmarkGroup
    ? Object.values(benchmarkGroup.rows.reduce((acc, row) => {
        const prev = acc[row.material];
        if (!prev || Math.abs(Number(row.value)) > Math.abs(Number(prev.value))) acc[row.material] = row;
        return acc;
      }, {}))
    : [];

  const wheelScenarios = (wheel_lca?.scenarios || []).map((s) => ({
    ...s,
    shortName: String(s.scenario || '')
      .replace('Baseline Scenario', 'Baseline')
      .replace('Lever 1: Scrap Blend Alone', 'Scrap')
      .replace('Lever 2: Producer Factor Alone', 'Producer')
      .replace('Lever 3: Green Electricity Alone', 'Green RE')
      .replace('Combined Improved Scenario', 'Combined'),
  }));

  const wheelStagePie = (wheel_lca?.stage_breakdown || [])
    .filter((s) => /^A[1-5]/.test(String(s.stage || '')))
    .map((s, idx) => ({
      name: s.stage,
      value: Number(s.base_cutoff || 0),
      color: SERIES_COLORS[idx % SERIES_COLORS.length],
    }))
    .filter((s) => Number.isFinite(s.value) && s.value > 0);

  const elementWheelData = (materials || []).map((m, idx) => ({
    name: m.name === 'Aluminium (Wheel)' ? 'Aluminium' : m.name,
    value: Number(m.record_count || 0),
    factors: m.factors?.length || 0,
    color: ELEMENT_COLORS[idx % ELEMENT_COLORS.length],
  })).filter((e) => e.value > 0);
  const totalElementRecords = elementWheelData.reduce((sum, e) => sum + e.value, 0);

  const compMaterials = material_composition?.materials || [];
  const totalAccountedMass = Number(material_composition?.total_accounted_mass_kg || 0);

  return (
    <div className="viz-stack">
      {/* ROW 1: MATERIAL EMISSION-FACTOR BENCHMARKS + WHEEL STAGE DONUT */}
      <div className="viz-split-even">
        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">VISUALIZATION 01 · SOURCE-UNIT BENCHMARKS</div>
              <h2>Material Emission-Factor Comparison</h2>
              <p>Only factors sharing the same reported unit and CO₂ / CO₂e basis appear together. This is a factor comparison, not a full lifecycle total.</p>
            </div>
            <span className="tag">{benchmarkGroup ? `${benchmarkGroup.rows.length} source records` : 'No comparable factors'}</span>
          </div>
          {benchmarkGroup && benchmarkRows.length > 0 ? (
            <>
              <div className="impact-chart-heading">
                <h3>{benchmarkGroup.unit}</h3>
                <span>{benchmarkGroup.basis} · {benchmarkRows.length} material pathways</span>
              </div>
              <div className="chart-wrap" style={{ height: 300 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={benchmarkRows} layout="vertical" margin={{ top: 4, right: 24, left: 10, bottom: 4 }}>
                    <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="#edf0f5" />
                    <XAxis type="number" tick={{ fontSize: 10, fill: '#64748b' }} axisLine={false} />
                    <YAxis type="category" dataKey="material" width={100} tick={{ fontSize: 11, fill: '#1E1E2C', fontWeight: 600 }} axisLine={false} />
                    <Tooltip formatter={(v) => [`${Number(v).toLocaleString('en-IN', { maximumFractionDigits: 4 })} ${benchmarkGroup.unit}`, 'Reported factor']} />
                    <Bar dataKey="value" name="Reported factor" radius={[0, 4, 4, 0]} barSize={16}>
                      {benchmarkRows.map((entry, idx) => <Cell key={`${entry.material}-${idx}`} fill={SERIES_COLORS[idx % SERIES_COLORS.length]} />)}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </>
          ) : (
            <div className="empty-state">No mass-normalised GHG factors were found in the loaded workbooks.</div>
          )}
        </section>

        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">COMPONENT-SPECIFIC · FOUR-RIM REFERENCE VEHICLE</div>
              <h2>Wheel Stage Breakdown</h2>
              <p>A1–A5 cradle-to-gate stages only; B1–B7 CO₂-only is separate</p>
            </div>
            <button className="text-action" style={{ padding: 0 }} onClick={() => { onSelectMaterial?.('Aluminium'); onNavigate('explorer'); }}>
              Details <ArrowRight size={14} />
            </button>
          </div>
          {wheelStagePie.length > 0 ? (
            <div className="donut-split">
              <div className="chart-wrap" style={{ height: 225 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={wheelStagePie}
                      dataKey="value"
                      nameKey="name"
                      cx="50%"
                      cy="50%"
                      innerRadius={52}
                      outerRadius={82}
                      paddingAngle={3}
                    >
                      {wheelStagePie.map((entry) => (
                        <Cell key={entry.name} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip formatter={(v) => `${safeNum(v)} kg CO₂e`} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              <div className="donut-legend">
                {wheelStagePie.map((s) => (
                  <div className="donut-legend-row" key={s.name}>
                    <span className="dl-label"><i style={{ background: s.color }}></i>{s.name}</span>
                    <b>{safeNum(s.value)} kg</b>
                  </div>
                ))}
                <div className="donut-total">
                  <span>Base A1–A5 total</span>
                  <strong>{wheelScenarios[0]?.cradle_to_gate_ghg_kgco2e != null ? `${safeNum(wheelScenarios[0].cradle_to_gate_ghg_kgco2e)} kg` : 'Not available'}</strong>
                </div>
              </div>
            </div>
          ) : (
            <div className="empty-state">Wheel stage breakdown is unavailable.</div>
          )}
        </section>
      </div>

      {/* ROW 2: ALUMINIUM RIM SCENARIOS + 7-MATERIAL ELEMENT WHEEL */}
      <div className="viz-split-even">
        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">VISUALIZATION 02 · SCENARIO COMPARISON</div>
              <h2>Aluminium Rim A1–A5 Scenarios</h2>
              <p>Workbook-derived cradle-to-gate impact for four rims per provisional reference vehicle; use phase is separate.</p>
            </div>
          </div>
          {wheelScenarios.length > 0 ? (
            <div className="chart-wrap" style={{ height: 245 }}>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={wheelScenarios} margin={{ top: 10, right: 10, left: -12, bottom: 8 }}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#edf0f5" />
                  <XAxis dataKey="shortName" interval={0} tick={{ fontSize: 10, fill: '#1E1E2C', fontWeight: 600 }} axisLine={false} tickLine={false} />
                  <YAxis yAxisId="left" tick={{ fontSize: 10, fill: '#64748b' }} axisLine={false} tickLine={false} />
                  <Tooltip content={<WheelTooltip />} cursor={{ fill: '#f8fafc' }} />
                  <Legend wrapperStyle={{ fontSize: 11 }} />
                  <Bar yAxisId="left" dataKey="cradle_to_gate_ghg_kgco2e" name="GHG (kg CO₂e)" radius={[5, 5, 0, 0]} barSize={30}>
                    {wheelScenarios.map((entry, idx) => (
                      <Cell key={entry.scenario} fill={SERIES_COLORS[idx % SERIES_COLORS.length]} />
                    ))}
                  </Bar>
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          ) : (
            <div className="empty-state">Wheel scenario data is unavailable.</div>
          )}
        </section>

        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">VISUALIZATION 03 · 7-MATERIAL ELEMENT WHEEL</div>
              <h2>Material Research Coverage</h2>
              <p>Database record distribution across the 7 researched material categories (record counts, not vehicle mass or emissions).</p>
            </div>
            <span className="tag">{elementWheelData.length} / 7 materials</span>
          </div>
          {elementWheelData.length > 0 ? (
            <div className="donut-split">
              <div className="chart-wrap" style={{ height: 225 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={elementWheelData}
                      dataKey="value"
                      nameKey="name"
                      cx="50%"
                      cy="50%"
                      innerRadius={48}
                      outerRadius={80}
                      paddingAngle={2}
                    >
                      {elementWheelData.map((entry) => (
                        <Cell key={entry.name} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip formatter={(v, name, p) => [`${v} records (${p?.payload?.factors ?? 0} factors)`, name]} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              <div className="donut-legend">
                {elementWheelData.map((e) => (
                  <div className="donut-legend-row" key={e.name}>
                    <span className="dl-label"><i style={{ background: e.color }}></i>{e.name}</span>
                    <b>{e.value} ({totalElementRecords > 0 ? ((e.value / totalElementRecords) * 100).toFixed(1) : '0.0'}%)</b>
                  </div>
                ))}
              </div>
            </div>
          ) : (
            <div className="empty-state">No material records loaded.</div>
          )}
        </section>
      </div>

      {/* ROW 3: EV MATERIAL COMPOSITION & UTILIZATION (REPLACES WHEEL STAGE CONTRIBUTION) */}
      <section className="panel">
        <div className="section-title">
          <div>
            <div className="eyebrow">VISUALIZATION 04 · PARTIAL PROTOTYPE MATERIAL COMPOSITION</div>
            <h2>EV Material Composition &amp; Utilization</h2>
            <p>
              Provisional 4-wheel EV material mass distribution across the 7 researched categories based on current prototype component BOMs (not lifecycle emissions).
            </p>
          </div>
          <span className="tag">{totalAccountedMass > 0 ? `${totalAccountedMass.toFixed(2)} kg accounted` : 'BOM Unavailable'}</span>
        </div>

        {compMaterials.length > 0 && totalAccountedMass > 0 ? (
          <>
            <div style={{ display: 'flex', height: 36, borderRadius: 8, overflow: 'hidden', border: '1px solid #e2e8f0', marginBottom: 14 }}>
              {compMaterials.map((m) => (
                <div
                  key={m.material}
                  title={`${m.material}: ${m.quantity_kg.toFixed(2)} kg (${m.share_pct.toFixed(1)}%) — ${m.classification}`}
                  style={{
                    width: `${m.share_pct}%`,
                    background: m.color,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    color: '#fff',
                    fontSize: 11,
                    fontWeight: 700,
                    minWidth: m.share_pct > 5 ? 30 : 4,
                  }}
                >
                  {m.share_pct >= 8 ? `${m.share_pct.toFixed(1)}%` : ''}
                </div>
              ))}
            </div>

            <div className="table-scroll">
              <table>
                <thead>
                  <tr>
                    <th>Colour</th>
                    <th>Material</th>
                    <th style={{ textAlign: 'right' }}>Quantity (kg)</th>
                    <th style={{ textAlign: 'right' }}>Share (%)</th>
                    <th>Component Usage &amp; Basis</th>
                  </tr>
                </thead>
                <tbody>
                  {compMaterials.map((m) => (
                    <tr key={m.material}>
                      <td><span style={{ display: 'inline-block', width: 14, height: 14, borderRadius: 4, background: m.color }}></span></td>
                      <td><b>{m.material}</b></td>
                      <td style={{ textAlign: 'right' }}><b>{m.quantity_kg.toFixed(2)}</b></td>
                      <td style={{ textAlign: 'right' }}><b>{m.share_pct.toFixed(2)}%</b></td>
                      <td>
                        <div>{m.component_link}</div>
                        <small style={{ color: '#56645b' }}>{m.classification} · {m.source}</small>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="note-box warning" style={{ marginTop: 12 }}>
              <AlertTriangle size={17} />
              <span>
                <b>Partial Prototype Material Composition:</b> {material_composition.coverage_note}
              </span>
            </div>
          </>
        ) : (
          <div className="note-box">
            <Info size={17} />
            <span>Sufficient verified BOM mass data is currently unavailable to compute vehicle material composition.</span>
          </div>
        )}
      </section>
    </div>
  );
}
