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

  return (
    <div className="explorer-extras">
      <div className="content-grid">
        <div className="subpanel">
          <div className="eyebrow">INDIAN STEEL INDUSTRY · FY 2023-24</div>
          <h3>Crude steelmaking route mix (144.3 MT)</h3>
          <p className="subdesc">Source: MoS / GSI FY2023-24. Crude steel (tcs) routes differ from finished automotive coil (tfs).</p>
          <div className="donut-split">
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
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">RECYCLING & END-OF-LIFE</div>
          <h3>Scrap & circularity benchmarks</h3>
          <div className="mini-list">
            {eol.map((row) => (
              <div className="mini-row" key={row.EOL_ID}>
                <div>
                  <b>{row.Parameter}</b>
                  <small>{row.Numerator_Denominator_Basis} · {row.Geography} ({row.Reporting_Year})</small>
                </div>
                <span className="quality-pill">{row.Value} {row.Unit}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      <h3 className="subheading">Candidate automotive steel grades for 4W EV chassis</h3>
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th>Grade / Spec</th>
              <th>Standard & Form</th>
              <th>Candidate EV Chassis Application</th>
              <th>Route & Availability</th>
            </tr>
          </thead>
          <tbody>
            {applicability.map((a) => (
              <tr key={a.Spec_ID}>
                <td><b>{a.Steel_Grade}</b><small>{a.Spec_ID} · {a.Application_Status}</small></td>
                <td>{a.Standard}<small>{a.Product_Form}</small></td>
                <td>{a.Candidate_4W_EV_Chassis_Application}<small>{a.Mechanical_Properties}</small></td>
                <td>{a.Manufacturing_Route}<small>{a.Indian_Availability}</small></td>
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
              <div className="mini-row" key={a.Assumption_ID}>
                <div>
                  <b>{a.Category} ({a.Approval_Status})</b>
                  <small>{a.Description}</small>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">DATA GAPS REGISTER</div>
          <h3>Missing data blocking chassis component LCA</h3>
          <div className="mini-list">
            {gaps.map((g) => (
              <div className="mini-row" key={g.Gap_ID}>
                <div>
                  <b>{g.Gap_ID} · {g.Lifecycle_Stage}</b>
                  <small>{g.Missing_Parameter} — {g.Impact_on_LCA}</small>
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
    .filter((s) => !s.stage.includes('Total') && !s.stage.includes('Headline'))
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
          <b>Component-Specific Record:</b> This dataset models <b>1 cast aluminium alloy wheel (10.5 kg finished mass, 15x6J A356.2)</b>. It is not a generic vehicle-level aluminium dataset. Cut-off and Avoided-Burden EoL results are kept strictly separate.
        </span>
      </div>

      <div className="content-grid">
        <div className="subpanel">
          <div className="eyebrow">DECARBONISATION LEVERS · CRADLE-TO-GATE</div>
          <h3>5-Scenario comparison (kg CO₂e / wheel)</h3>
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
                    <td><strong>{s.cradle_to_gate_ghg_kgco2e?.toFixed(4)}</strong><small>kg CO₂e/wheel</small></td>
                    <td>{s.cradle_to_gate_energy_mj?.toFixed(1)}</td>
                    <td><span className="quality-pill">{s.reduction_pct?.toFixed(2)}%</span></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">STAGE-WISE CONTRIBUTION</div>
          <h3>Baseline vs Combined Improved (Cut-off)</h3>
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

      <h3 className="subheading">Cradle-to-Gate vs Cradle-to-Grave (Cut-off vs Avoided Burden)</h3>
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th>Lifecycle Stage</th>
              <th>Base (Cut-off)</th>
              <th>Improved (Cut-off)</th>
              <th>Base (Avoided Burden)</th>
              <th>Improved (Avoided Burden)</th>
            </tr>
          </thead>
          <tbody>
            {stages.map((s) => (
              <tr key={s.stage}>
                <td><b>{s.stage}</b></td>
                <td>{s.base_cutoff?.toFixed(4)} kg CO₂e</td>
                <td>{s.improved_cutoff?.toFixed(4)} kg CO₂e</td>
                <td>{s.base_avoided_burden?.toFixed(4)} kg CO₂e</td>
                <td>{s.improved_avoided_burden?.toFixed(4)} kg CO₂e</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="content-grid" style={{ marginTop: 16 }}>
        <div className="subpanel">
          <div className="eyebrow">OPTIONAL USE PHASE EXTENSION (EXCLUDED FROM HEADLINE)</div>
          <h3>Illustrative fuel-mass sensitivity</h3>
          <div className="mini-list">
            {usePhase.map((u) => (
              <div className="mini-row" key={u.case}>
                <div>
                  <b>{u.case}</b>
                  <small>{u.fuel_slope_l_per_100km_100kg} L/100km per 100kg · {u.service_life_km?.toLocaleString('en-IN')} km · {u.status}</small>
                </div>
                <span className="quality-pill">{u.lifetime_fuel_ghg_kgco2e?.toFixed(2)} kg CO₂e</span>
              </div>
            ))}
          </div>
        </div>

        <div className="subpanel">
          <div className="eyebrow">TRACEABLE LCI INPUTS</div>
          <h3>Key engineering parameters ({inputs.length})</h3>
          <div className="mini-list" style={{ maxHeight: 210, overflow: 'auto' }}>
            {inputs.map((inp) => (
              <div className="mini-row" key={inp.Parameter_Code}>
                <div>
                  <b>{inp.Parameter}</b>
                  <small>{inp.Source} ({inp.Year}) · {inp['Data Status / Tag']}</small>
                </div>
                <span className="quality-pill">{inp.Value} {inp.Unit}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
