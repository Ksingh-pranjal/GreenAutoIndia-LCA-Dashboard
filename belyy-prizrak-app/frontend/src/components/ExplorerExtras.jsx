import React from 'react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, Legend, PieChart, Pie, Cell } from 'recharts';
import { AlertTriangle } from 'lucide-react';

const ROUTE_COLORS = ['#3B8FF3', '#34B1AA', '#F29F67', '#E0B50F'];

export function SteelExplorerDetails({ details }) {
  if (!details) return null;
  const routes = details.production_routes || [];
  const crudeRoutes = routes
    .filter((r) => String(r.Stage_Type).toLowerCase().includes('crude'))
    .map((r) => ({
      name: String(r.Route_Name || '').split(' (')[0],
      value: Number(r.Share_Pct || 0),
      mt: r.Production_FY24_MT,
    }));
  const applicability = details.applicability || [];
  const eol = details.recycling_eol || [];
  const assumptions = details.assumptions || [];
  const gaps = details.missing_gaps || [];
  const supply = details.supply_chain || [];
  const supplyMetrics = supply.filter((r) => /production|capacity/i.test(String(r.Parameter_Name || r["Parameter name"] || "")));

  return (
    <div className="explorer-extras">
      <div className="content-grid">
        <div className="subpanel">
          <div className="eyebrow">INDIAN STEEL INDUSTRY · FY 2023-24</div>
          <h3>Indian steel supply-chain indicators</h3>
          <p className="subdesc">Shows Indian steelmaking route shares and capacity indicators as reported (crude steel tcs vs finished coil tfs).</p>
          {crudeRoutes.length ? <div className="donut-split">
            <div className="chart-wrap" style={{ height: 200 }}>
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie data={crudeRoutes} dataKey="value" nameKey="name" cx="50%" cy="50%" innerRadius={48} outerRadius={76} paddingAngle={3}>
                    {crudeRoutes.map((entry, idx) => (
                      <Cell key={entry.name} fill={ROUTE_COLORS[idx % ROUTE_COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip formatter={(v, name, p) => [`${v}% (${p.payload.mt} MT)`, name]} />
                </PieChart>
              </ResponsiveContainer>
            </div>
            <div className="donut-legend">
              {crudeRoutes.map((r, idx) => (
                <div className="donut-legend-row" key={r.name}>
                  <span className="dl-label"><i style={{ background: ROUTE_COLORS[idx % ROUTE_COLORS.length] }}></i>{r.name}</span>
                  <b>{r.value}% ({r.mt} MT)</b>
                </div>
              ))}
            </div>
          </div> : <div className="mini-list">{supplyMetrics.length ? supplyMetrics.map((r) => (
            <div className="mini-row" key={r.Unique_ID || r["Unique ID"] || r.Parameter_Name}>
              <div><b>{r.Parameter_Name || r["Parameter name"]}</b><small>{r.Geography} · {r.Data_Year || r["Data year"]} · {r.Source_ID || r["Source ID"]}</small></div>
              <span className="quality-pill">{r.Value} {r.Unit}</span>
            </div>
          )) : <div className="empty-state">No quantified route-share or production indicator was found in this workbook.</div>}</div>}
        </div>

        <div className="subpanel">
          <div className="eyebrow">RECYCLING & END-OF-LIFE</div>
          <h3>Scrap & circularity benchmarks</h3>
          <div className="mini-list">
            {eol.map((row) => (
              <div className="mini-row" key={row.EOL_ID || row.Unique_ID || row["Unique ID"] || row.Parameter_Name}>
                <div>
                  <b>{row.Parameter || row.Parameter_Name || row["Parameter name"]}</b>
                  <small>{row.Numerator_Denominator_Basis || row.Lifecycle_Stage || row["Lifecycle stage"]} · {row.Geography} ({row.Reporting_Year || row.Data_Year || row["Data year"]})</small>
                </div>
                <span className="quality-pill">{row.Value} {row.Unit}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      <h3 className="subheading">Candidate automotive steel grades for 4W EV structural backbone</h3>
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th>Grade / Spec</th>
              <th>Standard & Form</th>
              <th>Candidate EV Structural Backbone Application</th>
              <th>Route & Availability</th>
            </tr>
          </thead>
          <tbody>
            {applicability.map((a) => (
              <tr key={a.Spec_ID || a.Unique_ID || a["Unique ID"] || a.Parameter_Name}>
                <td><b>{a.Steel_Grade || a.Parameter_Name || a["Parameter name"]}</b><small>{a.Spec_ID || a.Unique_ID || a["Unique ID"]} · {a.Application_Status || a.Data_Quality_Status || a["Data quality status"]}</small></td>
                <td>{a.Standard || a.Unit}<small>{a.Product_Form || a.Value}</small></td>
                <td>{a.Candidate_4W_EV_Chassis_Application || a.Limitations}<small>{a.Mechanical_Properties || a.Source_URL_or_Document}</small></td>
                <td>{a.Manufacturing_Route || a.Geography}<small>{a.Indian_Availability || a.Data_Quality_Status || a["Data quality status"]}</small></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="content-grid" style={{ marginTop: 16 }}>
        <div className="subpanel">
          <div className="eyebrow">SCIENTIFIC GUARDRAILS</div>
          <h3>Assumptions & boundary rules</h3>
          <div className="mini-list">
            {assumptions.map((a) => (
              <div className="mini-row" key={a.Assumption_ID || a.Unique_ID || a["Unique ID"] || a.Parameter_Name}>
                <div>
                  <b>{a.Category || a.Parameter_Name || a["Parameter name"]} ({a.Approval_Status || a.Data_Quality_Status || a["Data quality status"]})</b>
                  <small>{a.Description || a.Value || a.Limitations}</small>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">COMPONENT RESEARCH AREA · STRUCTURAL BACKBONE</div>
          <h3>Structural Backbone specific data gaps</h3>
          <p className="subdesc" style={{ marginBottom: 8 }}>Component-specific BOM, grade, stamping &amp; logistics gaps for the EV Structural Backbone (see the 7-material Research Gaps Register below for full project coverage).</p>
          <div className="mini-list">
            {gaps.map((g) => (
              <div className="mini-row" key={g.Gap_ID || g.Unique_ID || g["Unique ID"] || g.Parameter_Name}>
                <div>
                  <b>{g.Gap_ID || g.Unique_ID || g["Unique ID"]} · {g.Lifecycle_Stage || g.Lifecycle_Stage || g["Lifecycle stage"]}</b>
                  <small>{g.Missing_Parameter || g.Parameter_Name || g["Parameter name"]} — {g.Limitations || g.Value}</small>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export function WheelExplorerDetails({ details }) {
  if (!details) return null;
  const scenarios = details.scenarios || [];
  const stages = details.stage_breakdown || [];
  const usePhase = details.use_phase_extension || [];
  const inputs = details.inputs || [];

  const stageChart = stages
    .filter((s) => /^A[1-5]/.test(String(s.stage || '')))
    .map((s) => ({
      stage: s.stage.replace('Stage 1: ', '').replace('Stage 2: ', '').replace('Stage 3: ', '').replace('Stage 5: ', '').replace(' (Scenario)', ''),
      'Base (Cut-off)': s.base_cutoff,
      'Improved (Cut-off)': s.improved_cutoff,
    }));

  return (
    <div className="explorer-extras">
      <div className="note-box warning" style={{ marginBottom: 16 }}>
        <AlertTriangle size={17} />
        <span>
          <b>Component-Specific Record:</b> This dataset models <b>four cast A356.2 alloy wheel rims (10.5 kg each) per MG Windsor EV reference vehicle</b>. A1–A5, B1–B7 and C1–C4 are kept in their reported gas bases; Module D remains separate.
        </span>
      </div>

      <div className="content-grid">
        <div className="subpanel">
          <div className="eyebrow">DECARBONISATION LEVERS · CRADLE-TO-GATE</div>
          <h3>Workbook scenario comparison (kg CO₂e / 4 rims)</h3>
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Scenario</th>
                  <th>Cradle-to-Gate GHG</th>
                  <th>Energy (MJ)</th>
                  <th>Reduction</th>
                </tr>
              </thead>
              <tbody>
                {scenarios.map((s) => (
                  <tr key={s.scenario}>
                    <td><b>{s.scenario}</b><small>{s.primary_source}</small></td>
                    <td><strong>{s.cradle_to_gate_ghg_kgco2e?.toFixed(4)}</strong><small>kg CO₂e / 4 rims</small></td>
                    <td>{s.cradle_to_gate_energy_mj == null ? "Not reported" : s.cradle_to_gate_energy_mj.toFixed(1)}</td>
                    <td><span className="quality-pill">{s.reduction_pct?.toFixed(2)}%</span></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">STAGE-WISE CONTRIBUTION · INDICATOR: GWP (kg CO₂e / 4 rims)</div>
          <h3>A1–A5 stage breakdown (base vs improved)</h3>
          <p className="subdesc">Shows emissions at each cradle-to-gate lifecycle stage for the 4-rim Aluminium Alloy Wheel (Source: aluminum_LCA_master_v2.xlsx).</p>
          <div className="chart-wrap" style={{ height: 220 }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={stageChart} margin={{ top: 8, right: 8, left: -14, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#edf0f5" />
                <XAxis dataKey="stage" interval={0} tick={{ fontSize: 10, fill: '#1E1E2C', fontWeight: 600 }} axisLine={false} tickLine={false} />
                <YAxis tick={{ fontSize: 10, fill: '#64748b' }} axisLine={false} tickLine={false} />
                <Tooltip />
                <Legend wrapperStyle={{ fontSize: 10 }} />
                <Bar dataKey="Base (Cut-off)" fill="#F29F67" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Improved (Cut-off)" fill="#34B1AA" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <h3 className="subheading">Lifecycle modules — values shown on their reported gas basis</h3>
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th>Lifecycle Stage</th>
              <th>Base (Cut-off)</th>
              <th>Improved (Cut-off)</th>

            </tr>
          </thead>
          <tbody>
            {stages.map((s) => (
              <tr key={s.stage}>
                <td><b>{s.stage}</b></td>
                <td>{s.base_cutoff == null ? '—' : `${s.base_cutoff.toFixed(4)} ${String(s.stage).startsWith('B1') ? 'kg CO₂' : 'kg CO₂e'}`}</td>
                <td>{s.improved_cutoff == null ? '—' : `${s.improved_cutoff.toFixed(4)} ${String(s.stage).startsWith('B1') ? 'kg CO₂' : 'kg CO₂e'}`}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="content-grid" style={{ marginTop: 16 }}>
        <div className="subpanel">
          <div className="eyebrow">USE PHASE · REPORTED SEPARATELY</div>
          <h3>Workbook use-phase record</h3>
          <div className="mini-list">
            {usePhase.length ? usePhase.map((u) => (
              <div className="mini-row" key={u.case}>
                <div>
                  <b>{u.case}</b>
                  <small>{u.fuel_slope_l_per_100km_100kg} L/100km per 100kg · {u.service_life_km?.toLocaleString('en-IN')} km · {u.status}</small>
                </div>
                <span className="quality-pill">{u.lifetime_fuel_ghg_kgco2e?.toFixed(2)} kg CO₂e</span>
              </div>
            )) : <div className="empty-state">Use-phase energy is reported in the workbook as CO₂-only and is shown separately in the component calculator.</div>}
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">TRACEABLE LCI INPUTS</div>
          <h3>Key engineering parameters ({inputs.length})</h3>
          <div className="mini-list" style={{ maxHeight: 210, overflow: 'auto' }}>
            {inputs.map((inp) => (
              <div className="mini-row" key={inp["Unique ID"] || inp.Unique_ID || inp.Parameter_Code || inp["Parameter name"]}>
                <div>
                  <b>{inp['Parameter name'] || inp.Parameter_Name || inp.Parameter || 'Workbook input'}</b>
                  <small>{inp['Source URL/document'] || inp.Source_URL_or_Document || inp['Source ID'] || inp.Source_ID || 'See source register'} · {inp['Data quality status'] || inp.Data_Quality_Status || 'Classification not stated'}</small>
                </div>
                <span className="quality-pill">{inp.Value ?? 'Not found'} {inp.Unit || ''}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export function ResearchGapsRegister({ register, activeMaterial }) {
  const materials = register?.materials || [];
  const backbone = register?.structural_backbone;
  const [filterMode, setFilterMode] = React.useState('all'); // 'all' | 'selected'
  const canonical = (n) => (n === 'Aluminium (Wheel)' ? 'Aluminium' : n);
  const shownMaterials = filterMode === 'selected'
    ? materials.filter((m) => m.material === canonical(activeMaterial))
    : materials;

  if (!materials.length) {
    return (
      <div className="note-box">
        <span>Research Gaps Register data is currently unavailable.</span>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8 }}>
        <div className="material-tabs" style={{ borderBottom: 0, paddingBottom: 0 }}>
          <button
            type="button"
            className={filterMode === 'all' ? 'material-tab selected' : 'material-tab'}
            onClick={() => setFilterMode('all')}
          >
            All 7 Materials ({materials.length})
          </button>
          <button
            type="button"
            className={filterMode === 'selected' ? 'material-tab selected' : 'material-tab'}
            onClick={() => setFilterMode('selected')}
          >
            Selected Material Only ({canonical(activeMaterial)})
          </button>
        </div>
      </div>

      {shownMaterials.map((mat) => (
        <div key={mat.material} className="subpanel" style={{ border: '1px solid #d5e0d8', borderRadius: 12, padding: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8, marginBottom: 10 }}>
            <div>
              <div className="eyebrow">{mat.source_workbook}</div>
              <h3 style={{ margin: '2px 0' }}>{mat.material}</h3>
            </div>
            <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
              <span className="comp-badge badge-verified">{mat.resolved_count} Resolved / Proxy</span>
              {mat.partial_count > 0 && <span className="comp-badge badge-partial">{mat.partial_count} Partial</span>}
              <span className="comp-badge badge-pending">{mat.open_count} Open / Accepted</span>
            </div>
          </div>
          {mat.gaps?.length ? (
            <div className="table-scroll">
              <table>
                <thead>
                  <tr>
                    <th>Gap ID &amp; Original Research Gap</th>
                    <th>Resolution</th>
                    <th>Current Evidence</th>
                    <th>Source</th>
                    <th>Classification</th>
                    <th>Status</th>
                    <th>Remaining Limitation</th>
                  </tr>
                </thead>
                <tbody>
                  {mat.gaps.map((g, idx) => (
                    <tr key={`${mat.material}-${g.gap_id}-${idx}`}>
                      <td><b>{g.gap_id}</b><small>{g.original_gap}</small></td>
                      <td>{g.resolution}</td>
                      <td>{g.current_evidence}</td>
                      <td><small>{g.source}</small></td>
                      <td><span className="quality-pill">{g.data_classification}</span></td>
                      <td>
                        <span className={`comp-badge ${g.status === 'Resolved' ? 'badge-verified' : g.status.includes('Proxy') || g.status.includes('Partial') ? 'badge-partial' : 'badge-pending'}`}>
                          {g.status}
                        </span>
                      </td>
                      <td><small>{g.remaining_limitation}</small></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <div className="empty-state">No gap rows recorded in 13_DATA_GAPS for {mat.material}.</div>
          )}
        </div>
      ))}

      {backbone && (
        <div className="subpanel" style={{ border: '1px solid #d5e0d8', borderRadius: 12, padding: 14, background: '#f8fafc' }}>
          <div className="eyebrow">COMPONENT-LEVEL RESEARCH AREA · {backbone.source_workbook}</div>
          <h3 style={{ margin: '2px 0 6px' }}>{backbone.component}</h3>
          <p className="subdesc" style={{ marginBottom: 10 }}>{backbone.status}</p>
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Gap ID</th>
                  <th>Original Research Gap</th>
                  <th>Source</th>
                  <th>Status</th>
                  <th>Remaining Limitation</th>
                </tr>
              </thead>
              <tbody>
                {(backbone.gaps || []).map((g, idx) => (
                  <tr key={`sb-${g.gap_id}-${idx}`}>
                    <td><b>{g.gap_id}</b></td>
                    <td>{g.original_gap}</td>
                    <td><small>{g.source}</small></td>
                    <td><span className="comp-badge badge-pending">{g.status}</span></td>
                    <td><small>{g.remaining_limitation}</small></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
