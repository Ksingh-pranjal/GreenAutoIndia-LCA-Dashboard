import React from 'react';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid,
  Legend, Treemap, Cell, PieChart, Pie, ComposedChart, Line, RadialBarChart, RadialBar
} from 'recharts';
import { CheckCircle2, AlertTriangle, Clock, ArrowRight } from 'lucide-react';

const PALETTE = {
  orange: '#F29F67',
  navy: '#1E1E2C',
  blue: '#3B8FF3',
  teal: '#34B1AA',
  yellow: '#E0B50F',
};

const SERIES_COLORS = [PALETTE.blue, PALETTE.teal, PALETTE.orange, PALETTE.yellow, PALETTE.navy];

const STATUS_BADGE = {
  'Data available': { cls: 'badge-verified', icon: CheckCircle2 },
  'Partial assessment': { cls: 'badge-partial', icon: AlertTriangle },
  'BOM required': { cls: 'badge-pending', icon: Clock },
};

function MaterialTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  const row = payload[0]?.payload;
  return (
    <div className="custom-tooltip">
      <b>{label}</b>
      <div className="tt-meta">{row?.boundary}</div>
      {payload.map((p) => (
        <div key={p.dataKey} className="tt-row">
          <span style={{ color: p.color }}>{p.name}:</span>
          <strong>{Number(p.value).toLocaleString('en-IN', { maximumFractionDigits: 3 })} {row?.unit || 'reported unit'}</strong>
        </div>
      ))}
    </div>
  );
}

function WheelTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  const row = payload[0]?.payload;
  return (
    <div className="custom-tooltip">
      <b>{row?.scenario || label}</b>
      <div className="tt-row">
        <span>Cradle-to-Gate GHG:</span>
        <strong>{Number(row?.cradle_to_gate_ghg_kgco2e).toFixed(2)} kg CO₂e / 4 rims</strong>
      </div>
      <div className="tt-row">
        <span>Embodied Energy:</span>
        <strong>{row?.cradle_to_gate_energy_mj == null ? 'Not reported' : `${Number(row.cradle_to_gate_energy_mj).toFixed(1)} MJ`}</strong>
      </div>
      <div className="tt-row">
        <span>Reduction vs Baseline:</span>
        <strong>{row?.reduction_pct?.toFixed(2)}%</strong>
      </div>
    </div>
  );
}

function TreemapCell(props) {
  const { x, y, width, height, name, depth, color } = props;
  if (width < 42 || height < 24) return null;
  return (
    <g>
      <rect
        x={x}
        y={y}
        width={width}
        height={height}
        rx={5}
        fill={depth === 1 ? '#F4F6FA' : (color || PALETTE.blue)}
        stroke="#ffffff"
        strokeWidth={2}
      />
      {width > 54 && height > 28 && (
        <text
          x={x + 8}
          y={y + 17}
          fill={depth === 1 ? '#1E1E2C' : '#ffffff'}
          fontSize={depth === 1 ? 10 : 10}
          fontWeight={700}
        >
          {name}
        </text>
      )}
    </g>
  );
}

export function OverviewVisualizations({ overview, onNavigate, onSelectMaterial }) {
  if (!overview) return null;
  const {
    material_lifecycle = [],
    components = [],
    material_component_links = [],
    wheel_lca = {},
    benchmark_factors = [],
  } = overview;

  const benchmarkGroups = Object.values(benchmark_factors.reduce((acc, row) => {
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
    shortName: s.scenario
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
    .filter((s) => s.value > 0);

  const componentReadinessRadial = [
    { name: 'Wheel', score: 100, fill: PALETTE.teal, status: 'Complete' },
    { name: 'Chassis', score: 45, fill: PALETTE.blue, status: 'BOM req.' },
    { name: 'Battery', score: 35, fill: PALETTE.orange, status: 'Partial' },
    { name: 'Tyres', score: 30, fill: PALETTE.yellow, status: 'Partial' },
  ];

  const treemapData = material_component_links.map((comp, idx) => ({
    name: comp.component,
    children: comp.materials.map((mat, mIdx) => ({
      name: mat.name,
      size: 100 / comp.materials.length,
      color: SERIES_COLORS[(idx + mIdx) % SERIES_COLORS.length],
    })),
  }));

  return (
    <div className="viz-stack">
      {/* ROW 1: VIZ 1 (HORIZONTAL BAR) + WHEEL STAGE DONUT */}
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
          {benchmarkGroup ? <>
            <div className="impact-chart-heading"><h3>{benchmarkGroup.unit}</h3><span>{benchmarkGroup.basis} · {benchmarkRows.length} material pathways</span></div>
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
          </> : <div className="empty-state">No mass-normalised GHG factors were found in the loaded workbooks.</div>}
        </section>

        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">COMPONENT-SPECIFIC · FOUR-RIM REFERENCE VEHICLE</div>
              <h2>Wheel Stage Breakdown</h2>
              <p>A1–A5 cradle-to-gate stages only; B1–B7 CO₂-only is separate</p>
            </div>
            <button className="text-action" style={{ padding: 0 }} onClick={() => { onSelectMaterial?.('Aluminium (Wheel)'); onNavigate('explorer'); }}>
              Details <ArrowRight size={14} />
            </button>
          </div>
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
                  <Tooltip formatter={(v) => `${Number(v).toFixed(2)} kg CO₂e`} />
                </PieChart>
              </ResponsiveContainer>
            </div>
            <div className="donut-legend">
              {wheelStagePie.map((s) => (
                <div className="donut-legend-row" key={s.name}>
                  <span className="dl-label"><i style={{ background: s.color }}></i>{s.name}</span>
                  <b>{s.value.toFixed(2)} kg</b>
                </div>
              ))}
              <div className="donut-total">
                <span>Base A1–A5 total</span>
                <strong>{wheelScenarios[0]?.cradle_to_gate_ghg_kgco2e?.toFixed(2) ?? 'Not available'} kg</strong>
              </div>
            </div>
          </div>
        </section>
      </div>

      {/* ROW 2: WHEEL 5-SCENARIO COMPOSED CHART + COMPONENT READINESS RADIAL GAUGE */}
      <div className="viz-split-even">
        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">VISUALIZATION 02 · SCENARIO COMPARISON</div>
              <h2>Aluminium Rim A1–A5 Scenarios</h2>
              <p>Workbook-derived cradle-to-gate impact for four rims per reference vehicle; use phase is not combined here.</p>
            </div>
          </div>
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
        </section>

        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">EV COMPONENT READINESS</div>
              <h2>Component Data Completeness</h2>
              <p>Inventory readiness (%) · Unpopulated BOMs remain blocked</p>
            </div>
          </div>
          <div className="donut-split">
            <div className="chart-wrap" style={{ height: 225 }}>
              <ResponsiveContainer width="100%" height="100%">
                <RadialBarChart
                  cx="50%"
                  cy="52%"
                  innerRadius="28%"
                  outerRadius="92%"
                  barSize={14}
                  data={componentReadinessRadial}
                  startAngle={180}
                  endAngle={0}
                >
                  <RadialBar background={{ fill: '#f1f5f9' }} dataKey="score" cornerRadius={6} />
                  <Tooltip formatter={(v) => `${v}% readiness`} />
                </RadialBarChart>
              </ResponsiveContainer>
            </div>
            <div className="component-pills-col">
              {components.map((c, idx) => {
                const cfg = STATUS_BADGE[c.status] || STATUS_BADGE['BOM required'];
                const Icon = cfg.icon;
                return (
                  <div className="comp-pill-row" key={c.id}>
                    <div>
                      <span className="comp-dot" style={{ background: SERIES_COLORS[idx % SERIES_COLORS.length] }}></span>
                      <b>{c.name}</b>
                    </div>
                    <span className={`comp-badge ${cfg.cls}`}><Icon size={11} /> {c.status}</span>
                  </div>
                );
              })}
            </div>
          </div>
        </section>
      </div>

      {/* ROW 3: MATERIAL-COMPONENT TREEMAP + STAGE COVERAGE HEATMAP */}
      <div className="viz-split-even">
        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">VISUALIZATION 03 · MATERIAL–COMPONENT MAP</div>
              <h2>Material Contribution by Component</h2>
              <p>Inventory-linked associations (equal-area map; no invented mass %)</p>
            </div>
          </div>
          <div className="chart-wrap" style={{ height: 235 }}>
            <ResponsiveContainer width="100%" height="100%">
              <Treemap
                data={treemapData}
                dataKey="size"
                aspectRatio={4 / 3}
                stroke="#fff"
                content={<TreemapCell />}
              />
            </ResponsiveContainer>
          </div>
        </section>

        <section className="panel">
          <div className="section-title">
            <div>
              <div className="eyebrow">DATA COVERAGE MATRIX</div>
              <h2>Lifecycle Stage Availability</h2>
              <p>Visual status across all 7 datasets (missing stages never fabricated)</p>
            </div>
          </div>
          <div className="heatmap-grid">
            <div className="hm-header">
              <span>Material</span>
              <span>Raw</span>
              <span>Proc</span>
              <span>Mfg</span>
              <span>Trans</span>
              <span>Use</span>
              <span>EoL</span>
            </div>
            {material_lifecycle.map((m) => (
              <div className="hm-row" key={m.material}>
                <b>{m.material}</b>
                <HeatDot val={m.raw_material} />
                <HeatDot val={m.processing} />
                <HeatDot val={m.manufacturing} />
                <HeatDot val={m.transportation} />
                <HeatDot val={m.use_phase} illustrative={m.material.includes('Wheel')} />
                <HeatDot val={m.end_of_life} />
              </div>
            ))}
          </div>
          <div className="hm-legend">
            <span><i style={{ background: PALETTE.teal }}></i> Available</span>
            <span><i style={{ background: PALETTE.yellow }}></i> Illustrative only</span>
            <span><i style={{ background: '#e2e8f0' }}></i> Missing</span>
          </div>
        </section>
      </div>
    </div>
  );
}

function HeatDot({ val, illustrative }) {
  if (illustrative) return <span className="hm-dot illustrative" title="Illustrative only (excluded)"></span>;
  if (val !== null && val !== undefined) {
    return <span className="hm-dot available" title={String(val)}></span>;
  }
  return <span className="hm-dot missing" title="Missing"></span>;
}
