import React, {useEffect, useMemo, useState} from 'react';
import {createRoot} from 'react-dom/client';
import {LayoutDashboard, Workflow, Calculator, Factory, FileUp, Search, ChevronDown, Leaf, Database, ShieldCheck, Info, Download, RefreshCw, Menu, X, CheckCircle2, AlertTriangle, FileText, UploadCloud, ChartNoAxesCombined, CarFront, BatteryCharging, CircleDot, ArrowRight, Scale, LogIn, LogOut, KeyRound} from 'lucide-react';
import {ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, PieChart, Pie, Cell, Legend, RadialBarChart, RadialBar} from 'recharts';
import {OverviewVisualizations} from './components/OverviewSection.jsx';
import {ResearchGapsRegister, SteelExplorerDetails, WheelExplorerDetails} from './components/ExplorerExtras.jsx';
import {ComparatorPage} from './components/ComparatorPage.jsx';
import {DismissibleModal, ErrorBoundary} from './components/UiHelpers.jsx';
import './style.css';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const nav = [
 {id:'overview',label:'Overview',icon:LayoutDashboard},
 {id:'explorer',label:'LCA Explorer',icon:Workflow},
 {id:'comparator',label:'Comparator',icon:Scale},
 {id:'calculator',label:'Calculation Engine',icon:Calculator},
 {id:'industry',label:'Indian Industry Database',icon:Factory},
 {id:'reports',label:'Report Updation Engine',icon:FileUp},
];
const money = n => Number(n||0).toLocaleString('en-IN',{maximumFractionDigits:3});
const CHART_COLORS=['#F29F67','#3B8FF3','#34B1AA','#E0B50F','#1E1E2C','#F2C4A7','#8AB8F4'];
const shortLabel=(v,max=23)=>String(v??'').length>max?String(v).slice(0,max-1)+'…':String(v??'');

function App(){
 const [page,setPage]=useState('overview'); const [materials,setMaterials]=useState([]); const [industry,setIndustry]=useState([]); const [insights,setInsights]=useState({materials:[],gwp_comparison:[],tyre_composition:[],industry:[],notes:[],research_gaps_register:null}); const [overview,setOverview]=useState(null); const [elecMeta,setElecMeta]=useState(null); const [mobile,setMobile]=useState(false); const [loadingData,setLoadingData]=useState(true); const [loadError,setLoadError]=useState('');
 const [authToken,setAuthToken]=useState(()=>localStorage.getItem('bp-auth-token')||'');
 const [authUser,setAuthUser]=useState(()=>{try{const raw=localStorage.getItem('bp-auth-user');return raw?JSON.parse(raw):null}catch{return null}});
 const [showSignIn,setShowSignIn]=useState(false); const [showAccountMenu,setShowAccountMenu]=useState(false); const [showChangePw,setShowChangePw]=useState(false);

 const loadInitial=()=>{setLoadingData(true);setLoadError('');const fetchJson=url=>fetch(url).then(r=>{if(!r.ok)throw new Error(`HTTP ${r.status}`);return r.json()});Promise.all([fetchJson(API+'/api/materials'),fetchJson(API+'/api/industry'),fetchJson(API+'/api/insights'),fetchJson(API+'/api/overview'),fetchJson(API+'/api/electricity-metadata').catch(()=>null)]).then(([m,i,x,o,em])=>{setMaterials(Array.isArray(m)?m:[]);setIndustry(Array.isArray(i)?i:[]);setInsights(x||{materials:[],gwp_comparison:[],tyre_composition:[],industry:[],notes:[],research_gaps_register:null});setOverview(o||null);setElecMeta(em)}).catch(err=>{setLoadError(err?.message||'Unable to reach LCA API backend.')}).finally(()=>setLoadingData(false))};
 useEffect(()=>{loadInitial()},[]);

 useEffect(()=>{if(!authToken)return;fetch(API+'/api/auth/me',{headers:{Authorization:'Bearer '+authToken}}).then(r=>r.ok?r.json():Promise.reject()).then(u=>{setAuthUser(u);localStorage.setItem('bp-auth-user',JSON.stringify(u));if(u.must_change_password)setShowChangePw(true)}).catch(()=>{setAuthToken('');setAuthUser(null);localStorage.removeItem('bp-auth-token');localStorage.removeItem('bp-auth-user')})},[authToken]);

 const onAuthSuccess=(token,user)=>{setAuthToken(token);setAuthUser(user);localStorage.setItem('bp-auth-token',token);localStorage.setItem('bp-auth-user',JSON.stringify(user));setShowSignIn(false);if(user?.must_change_password)setShowChangePw(true)};
 const signOut=()=>{setAuthToken('');setAuthUser(null);setShowAccountMenu(false);localStorage.removeItem('bp-auth-token');localStorage.removeItem('bp-auth-user')};

 const active=nav.find(n=>n.id===page)||nav[0];
 return <div className="app-shell">
  <header className="topbar">
   <button className="mobile-toggle" onClick={()=>setMobile(!mobile)} aria-label="Toggle navigation">{mobile?<X/>:<Menu/>}</button>
   <div className="brand"><img src="/logo.png"/><div><b>BELYY PRIZRAK</b><span>INDIA AUTOMOTIVE LCA PLATFORM</span></div></div>
   <nav className={mobile?'nav-links open':'nav-links'}>{nav.map(n=><button key={n.id} className={page===n.id?'nav-link active':'nav-link'} onClick={()=>{setPage(n.id);setMobile(false)}}>{n.label}</button>)}</nav>
   <div className="top-actions" style={{position:'relative'}}>
    {authUser ? (
     <>
      <button className="user-chip" onClick={()=>setShowAccountMenu(!showAccountMenu)} style={{cursor:'pointer',border:'1px solid #d5e0d8'}}>
       <div className="avatar">{(authUser.display_name||authUser.username||'U').slice(0,2).toUpperCase()}</div>
       <span>{authUser.display_name||authUser.username} ({authUser.role})</span>
       <ChevronDown size={14}/>
      </button>
      {showAccountMenu && (
       <div style={{position:'absolute',right:0,top:'110%',background:'#fff',border:'1px solid #d5e0d8',borderRadius:10,padding:10,minWidth:220,boxShadow:'0 10px 25px rgba(0,0,0,0.1)',zIndex:60}}>
        <div style={{fontSize:11,color:'#56645b',marginBottom:8}}>Signed in as <b>{authUser.username}</b><br/>Role: <b>{authUser.role}</b></div>
        <button className="btn secondary full" style={{marginBottom:6,justifyContent:'flex-start'}} onClick={()=>{setShowAccountMenu(false);setShowChangePw(true)}}><KeyRound size={14}/> Change Password</button>
        <button className="btn secondary full" style={{justifyContent:'flex-start'}} onClick={signOut}><LogOut size={14}/> Sign Out</button>
       </div>
      )}
     </>
    ) : (
     <button className="btn primary" onClick={()=>setShowSignIn(true)}><LogIn size={15}/> Sign In</button>
    )}
   </div>
  </header>
  <main className="main-wrap"><div className="page-heading"><div><h1>{active.label}</h1><p>{pageDescription(page)}</p></div><div className="heading-meta"><span className="tag"><ShieldCheck size={14}/> Research prototype</span></div></div>
   {loadError && <div className="error-box" style={{marginBottom:14,justifyContent:'space-between',alignItems:'center'}}><span><AlertTriangle size={16} style={{verticalAlign:'middle',marginRight:6}}/> Backend data unavailable ({loadError}). Navigation remains active.</span><button type="button" className="btn secondary" onClick={loadInitial}><RefreshCw size={14}/> Retry</button></div>}
   {loadingData && !overview && <div className="panel" style={{marginBottom:14}}><div className="empty-state">Loading LCA research datasets…</div></div>}
   <ErrorBoundary resetKey={page} fallbackTitle={`Unable to render ${active.label}`}>
    {page==='overview'&&<Overview materials={materials} insights={insights} overview={overview} onNavigate={setPage}/>}
    {page==='explorer'&&<Explorer materials={materials} insights={insights}/>} 
    {page==='comparator'&&<ComparatorPage apiUrl={API}/>}
    {page==='calculator'&&<CalculatorPage materials={materials} elecMeta={elecMeta}/>}
    {page==='industry'&&<Industry rows={industry} insights={insights} materials={materials}/>}
    {page==='reports'&&<Reports authToken={authToken} authUser={authUser} onAuthSuccess={onAuthSuccess} onOpenSignIn={()=>setShowSignIn(true)}/>}
   </ErrorBoundary>
   <footer className="footer"><span>© 2026 Belyy Prizrak · Automotive Life Cycle Assessment</span><span>Research prototype · India-specific dataset initiative</span></footer>
  </main>
  {showSignIn && <SignInModal apiUrl={API} onClose={()=>setShowSignIn(false)} onSuccess={onAuthSuccess}/>}
  {showChangePw && authToken && <ChangePasswordModal apiUrl={API} token={authToken} mandatory={Boolean(authUser?.must_change_password)} onClose={()=>setShowChangePw(false)} onUpdated={(tok)=>{setAuthToken(tok);localStorage.setItem('bp-auth-token',tok);setAuthUser(u=>({...u,must_change_password:false}));setShowChangePw(false)}}/>}
 </div>
}
function pageDescription(p){return ({overview:'A consolidated view of material datasets, lifecycle coverage and project readiness.',explorer:'Explore material pathways, source-backed emission factors and available lifecycle inventory.',comparator:'Compare environmental impact across alternative material sourcing, manufacturing and lifecycle pathways.',calculator:'Run transparent, parameter-driven component calculations using the uploaded material datasets.',industry:'Explore Indian producers, facilities, manufacturing routes and supply-chain context.',reports:'Upload source documents, inspect the review queue and retain human approval over dataset updates.'})[p]}
function PageTitle({kicker,title,desc,action}){return <div className="section-title"><div><div className="eyebrow">{kicker}</div><h2>{title}</h2>{desc&&<p>{desc}</p>}</div>{action}</div>}
function Overview({materials,insights,overview,onNavigate}){
 const totalRecords=materials.reduce((sum,m)=>sum+(m.record_count||0),0);
 const totalFactors=materials.reduce((sum,m)=>sum+(m.factors?.length||0),0);
 return <>
  <div className="hero-panel"><div className="hero-copy"><span className="hero-kicker"><Leaf size={14}/> INDIA-SPECIFIC AUTOMOTIVE LCA</span><h2>Evidence made<br/><em>understandable.</em></h2><p>Explore lifecycle emissions, component hotspots and material relationships across an India-focused passenger EV research model.</p><div className="hero-actions"><button className="btn primary" onClick={()=>onNavigate('explorer')}>Explore material insights <ArrowRight size={16}/></button><button className="btn ghost-light" onClick={()=>onNavigate('calculator')}>Open calculation engine</button></div></div><div className="hero-visual"><div className="orbit orbit-one"></div><div className="orbit orbit-two"></div><div className="hero-car"><CarFront size={76} strokeWidth={1.1}/></div><div className="orbit-label label-a"><BatteryCharging size={15}/> BATTERY</div><div className="orbit-label label-b"><CircleDot size={15}/> TYRE</div><div className="orbit-label label-c"><Factory size={15}/> STRUCTURAL BACKBONE</div></div></div>
  <div className="stats-grid"><Stat icon={Database} label="Material datasets" value={materials.length||'—'} note="Steel and aluminium included"/><Stat icon={FileText} label="Source records" value={totalRecords.toLocaleString('en-IN')} note="Indexed from research workbooks"/><Stat icon={ChartNoAxesCombined} label="Factor options" value={totalFactors.toLocaleString('en-IN')} note="Source-labelled pathways"/><Stat icon={ShieldCheck} label="Data governance" value="Transparent" note="Proxy and missing data labelled"/></div>
  <OverviewVisualizations overview={overview} materials={materials} onNavigate={onNavigate}/>
  <div className="panel">
   <PageTitle kicker="RESEARCH EVIDENCE BASE" title="A connected component-level evidence base" desc="Status of all seven researched material categories—distinguishing material workbooks, Indian primary sources, international proxies, and component-level relationships requiring verification."/>
   {(overview?.evidence_base||[]).length > 0 ? (
    <div className="table-scroll">
     <table>
      <thead>
       <tr>
        <th>Material</th>
        <th>Available Research &amp; Sources</th>
        <th>Data Origin</th>
        <th>Connected EV Component</th>
        <th>Verification &amp; Completeness</th>
       </tr>
      </thead>
      <tbody>
       {(overview?.evidence_base||[]).map(ev=>(
        <tr key={ev.material}>
         <td><b>{ev.material}</b><small>{ev.source_workbook}</small></td>
         <td>
          <div>{ev.factor_count} emission factors · {ev.stages_covered?.length||0} lifecycle stages</div>
          <small style={{color:'#56645b'}}>{ev.stages_covered?.join(', ')||'Scope/register records'}</small>
         </td>
         <td>
          <div>{ev.indian_primary_count>0?`${ev.indian_primary_count} Indian primary`:'0 Indian primary'}</div>
          <small>{ev.indian_secondary_count} Indian secondary · {ev.proxy_count} international proxy</small>
         </td>
         <td><b>{ev.connected_component}</b></td>
         <td><span className={`comp-badge ${ev.material==='Aluminium'?'badge-partial':'badge-pending'}`}>{ev.relationship_status}</span></td>
        </tr>
       ))}
      </tbody>
     </table>
    </div>
   ) : (
    <div className="empty-state">Evidence base summary is unavailable.</div>
   )}
   <div className="note-box warning" style={{marginTop:12}}><Info size={17}/><span>A material research workbook does not automatically complete a component LCA. Structural Backbone, Battery Pack, and Tyre component totals still require verified OEM BOMs and primary Indian manufacturing inventories.</span></div>
  </div>
 </>
}
function Stat({icon:Icon,label,value,note}){return <div className="stat-card"><div className="stat-top"><span>{label}</span><div className="stat-icon"><Icon size={18}/></div></div><div className="stat-value">{value}</div><div className="stat-note">{note}</div></div>}
function Explorer({materials,insights}){
 const [selected,setSelected]=useState('Graphite'); const [query,setQuery]=useState('');
 const material=materials.find(m=>m.name===selected)||materials[0];
 const meta=(insights.materials||[]).find(m=>m.name===selected)||{};
 const insightRows=(insights.gwp_comparison||[]).filter(x=>x.material===selected);
 const factorRows=(material?.factors||[]).filter(x=>Number.isFinite(Number(x.value))).map(f=>({label:f.name,value:Number(f.value),unit:f.unit||'Unit not specified',geography:f.geography,nature:f.quality_badge||f.quality||'Workbook factor',functional_unit:material?.metadata?.functional_unit,boundary:f.boundary,source:f.source||f.source_id}));
 const sourceRows=insightRows.length?insightRows:factorRows;
 const impacts=sourceRows.filter(x=>(String(x.label)+' '+String(x.geography||'')+' '+String(x.nature||'')).toLowerCase().includes(query.toLowerCase()));
 const impactGroups=Object.values(impacts.reduce((acc,row)=>{const unit=row.unit||'Unit not specified';const functionalUnit=row.functional_unit||'Functional unit not specified';const key=unit+'||'+functionalUnit;(acc[key]??={unit,functionalUnit,rows:[]}).rows.push(row);return acc;},{})).map(g=>({...g,chartRows:[...g.rows].sort((a,b)=>Math.abs(Number(b.value))-Math.abs(Number(a.value))).slice(0,12)}));
 const fmt=v=>v===null||v===undefined||v===''?'Not found in dataset':String(v);
 const stageRows=meta.stages||[];
 return <div className="panel explorer-panel"><PageTitle kicker="MATERIAL INSIGHTS" title="Explore the lifecycle evidence" desc="All seven material datasets use the same visual explorer. Each chart preserves the source unit, geography and data classification; wheel and steel pathway detail is integrated into the same material view."/><div className="material-tabs">{materials.map(m=><button key={m.name} onClick={()=>{setSelected(m.name);setQuery('')}} className={selected===m.name?'material-tab selected':'material-tab'}>{m.name==='Aluminium (Wheel)'?'Aluminium':m.name}</button>)}</div>{material?<>
  <div className="explorer-summary"><div><div className="eyebrow">MATERIAL PROFILE</div><h3>{selected==='Aluminium (Wheel)'?'Aluminium':selected}</h3><p>{fmt(meta.functional_unit||material.metadata?.functional_unit)}</p></div><div className="explorer-count"><b>{impacts.length}</b><span>numeric pathways / factors</span></div></div>
  <div className="metric-cards"><div className="metric-card"><span>Workbook records</span><b>{material.record_count||0}</b><small>Extracted from source sheets</small></div><div className="metric-card"><span>Numeric GWP entries</span><b>{meta.gwp_count??(material.factors?.length||0)}</b><small>Source-labelled factors / pathways</small></div><div className="metric-card"><span>Proxy entries</span><b>{meta.proxy_count||0}</b><small>Explicitly proxy-labelled</small></div><div className="metric-card"><span>Lifecycle inventory flows</span><b>{stageRows.length}</b><small>Numeric process records extracted</small></div></div>
  {material.steel_details&&<SteelExplorerDetails details={material.steel_details}/>}
  {material.wheel_details&&<WheelExplorerDetails details={material.wheel_details}/>}
  <div className="panel-subsection"><PageTitle kicker="ENVIRONMENTAL IMPACT" title="Reported GWP pathways & emission factors" desc="Pathways are grouped by their original unit. Values with different functional units or boundaries are never combined on one axis."/><div className="table-toolbar"><div><h3>{impacts.length} source-backed numeric records</h3><p>{insightRows.length?'Research-register GWP values':'Workbook emission factors used where a curated GWP register is not available.'}</p></div><div className="searchbox"><Search size={15}/><input placeholder="Filter pathways" value={query} onChange={e=>setQuery(e.target.value)}/></div></div>
  {impactGroups.length?impactGroups.map((group,gi)=><div className="impact-chart-group" key={`${group.unit}-${group.functionalUnit}`}><div className="impact-chart-heading"><h3>{group.unit}</h3><span>Compares material emission factors per reported unit · Indicator: GWP · Scope: {group.functionalUnit} · {group.rows.length} records</span></div><div className="chart-wrap" style={{height:Math.max(260,group.chartRows.length*48)}}><ResponsiveContainer width="100%" height="100%"><BarChart data={group.chartRows} layout="vertical" margin={{left:8,right:32,top:8,bottom:8}} barCategoryGap="24%"><CartesianGrid strokeDasharray="3 3" horizontal={false}/><XAxis type="number" tick={{fontSize:11}}/><YAxis type="category" dataKey="label" width={190} tick={{fontSize:10,fill:'#39445a'}} tickFormatter={v=>shortLabel(v,28)} interval={0}/><Tooltip formatter={v=>[`${v} ${group.unit}`,'Reported value']}/><Bar dataKey="value" radius={[0,6,6,0]} maxBarSize={24}>{group.chartRows.map((d,i)=><Cell key={`${d.label}-${i}`} fill={CHART_COLORS[i%CHART_COLORS.length]}/>)}</Bar></BarChart></ResponsiveContainer></div></div>):<div className="empty-state">No numeric records match this filter. Clear the search to see all available pathways.</div>}
  <div className="evidence-cards">{impacts.map((f,i)=><div className="evidence-card" key={i}><div className="evidence-top"><b>{f.label}</b><span className={'data-badge '+(String(f.nature).includes('PROXY')?'proxy':String(f.nature).includes('SCENARIO')?'scenario':'')}>{f.nature||'CLASSIFICATION NOT STATED'}</span></div><div className="evidence-value">{money(f.value)} <small>{f.unit}</small></div><div className="evidence-meta"><span>Geography</span><b>{fmt(f.geography)}</b></div><div className="evidence-meta"><span>Functional unit</span><b>{fmt(f.functional_unit||material.metadata?.functional_unit)}</b></div><div className="evidence-meta"><span>System boundary / notes</span><b>{fmt(f.boundary)}</b></div><div className="evidence-meta"><span>Source reference</span><b>{fmt(f.source)}</b></div></div>)}</div></div>
  <div className="panel-subsection"><PageTitle kicker="LIFECYCLE INVENTORY" title="Process and stage information" desc="These are inventory flows from the workbooks, not necessarily emission contributions. Units and process stages are preserved as reported."/>{stageRows.length?<div className="stage-grid">{stageRows.map((r,i)=><div className="stage-card" key={i}><span>{r.stage}</span><b>{r.parameter}</b><strong>{r.value} {r.unit}</strong><small>{r.geography} · {r.nature}</small></div>)}</div>:<div className="empty-state">No numeric lifecycle inventory flows were extracted for this material. Its emission-factor and component-specific charts above remain available where source values exist.</div>}</div>
  <div className="panel-subsection"><PageTitle kicker="RESEARCH GAPS REGISTER (ALL 7 MATERIALS + STRUCTURAL BACKBONE)" title="Research progress, resolutions & remaining limitations" desc="Tracks original gaps across all 7 material categories and the Structural Backbone, showing whether gaps were resolved via Indian evidence, resolved with international proxies, or remain open."/><ResearchGapsRegister register={insights.research_gaps_register} activeMaterial={selected}/><div className="note-box" style={{marginTop:12}}><Info size={17}/><span>Reporting year, source quality and technology coverage are shown per pathway wherever the workbook supplies them. Gaps are never marked resolved without a supporting source reference.</span></div></div>
  </>:<div className="empty-state">No material workbook loaded.</div>}</div>
}
function CalculatorPage({materials,elecMeta}){
 const [material,setMaterial]=useState('Steel'); const [factorName,setFactorName]=useState(''); const [qty,setQty]=useState('1'); const [scenario,setScenario]=useState('Baseline'); const [transport,setTransport]=useState(false); const [distance,setDistance]=useState('500'); const [transportEf,setTransportEf]=useState('0.00996'); const [energy,setEnergy]=useState(''); const [grid,setGrid]=useState(''); const [showGridTip,setShowGridTip]=useState(false); const [result,setResult]=useState(null); const [error,setError]=useState(''); const [busy,setBusy]=useState(false);
 const m=materials.find(x=>x.name===material); const factors=m?.factors||[];
 const matElecProfile=elecMeta?.material_profiles?.[material];
 const indianGridInfo=elecMeta?.indian_grid_ef||{value:0.675,unit:'kg CO2/kWh',reference_year:'FY 2025-26',source:'Central Electricity Authority (CEA) CO2 Baseline Database v22.0',geographic_scope:'India National Grid',methodology:'Weighted average grid emission factor',tooltip:"The average greenhouse gas emissions associated with generating electricity supplied through India's electricity grid. It is used to estimate the emissions associated with electricity consumption when a more specific verified factor is unavailable."};
 useEffect(()=>{setFactorName(factors[0]?.name||'');setEnergy(matElecProfile?.electricity_kwh_per_kg!=null?String(matElecProfile.electricity_kwh_per_kg):'');setGrid(matElecProfile?.grid_ef?.value!=null?String(matElecProfile.grid_ef.value):String(indianGridInfo.value));setResult(null);setError('')},[material,materials.length,elecMeta]);
 const run=async()=>{setBusy(true);setError('');setResult(null);try{const payload={material,factor_name:factorName,quantity_kg:Number(qty),include_transport:transport,distance_km:Number(distance),transport_ef_kg_per_tkm:Number(transportEf),scenario};if(energy!=='')payload.manufacturing_kwh_per_kg=Number(energy);if(grid!=='')payload.grid_ef_kg_per_kwh=Number(grid);const r=await fetch(API+'/api/calculate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Calculation failed');setResult(d)}catch(e){setError(e.message)}finally{setBusy(false)}};
 return <div className="calc-layout"><section className="panel"><PageTitle kicker="PARAMETER INPUT" title="Material calculation" desc="Set the functional quantity and select a source-backed material factor. Electricity data is auto-selected from verified datasets or the Indian grid average."/><div className="form-grid"><Field label="Material"><select value={material} onChange={e=>setMaterial(e.target.value)}>{materials.map(x=><option key={x.name} value={x.name}>{x.name==='Aluminium'?'Aluminium (Material · Alloy Wheel application)':x.name}</option>)}</select></Field><Field label="Scenario"><select value={scenario} onChange={e=>setScenario(e.target.value)}><option>Baseline</option><option>Domestic pathway</option><option>Imported pathway</option><option>Low-carbon pathway</option><option>Custom sensitivity</option></select></Field><div className="field full-field"><label>Emission factor / pathway</label><select value={factorName} onChange={e=>setFactorName(e.target.value)}>{factors.map(f=><option key={f.name} value={f.name}>{f.name} — {f.value} {f.unit}</option>)}</select>{!factors.length&&<small>No factor options were extracted for this material.</small>}</div><Field label="Material quantity" suffix="kg"><input type="number" min="0.0001" step="any" value={qty} onChange={e=>setQty(e.target.value)}/></Field><Field label={<span>Manufacturing electricity {matElecProfile?.electricity_kwh_per_kg!=null?<small style={{color:'#34B1AA'}}>(Auto)</small>:<small style={{color:'#c26d18'}}>(Gap in dataset)</small>}</span>} suffix="kWh/kg"><input type="number" min="0" step="any" placeholder={matElecProfile?.electricity_kwh_per_kg!=null?String(matElecProfile.electricity_kwh_per_kg):'Unavailable in dataset'} value={energy} onChange={e=>setEnergy(e.target.value)}/></Field><div className="field"><label style={{display:'flex',alignItems:'center',gap:6}}>Indian Grid Emission Factor <button type="button" onClick={()=>setShowGridTip(!showGridTip)} title="About Indian Grid Emission Factor" style={{background:'none',border:'none',cursor:'pointer',padding:0,color:'#3B8FF3',display:'inline-flex'}}><Info size={14}/></button></label><div className="input-suffix"><input type="number" min="0" step="any" value={grid} onChange={e=>setGrid(e.target.value)}/><span>kg CO₂/kWh</span></div></div>{showGridTip&&<div className="note-box full-field" style={{marginTop:0}}><Info size={16}/><div><b>Indian Grid Emission Factor ({indianGridInfo.value} {indianGridInfo.unit})</b><p style={{margin:'4px 0'}}>{indianGridInfo.tooltip}</p><small>Year: {indianGridInfo.reference_year} · Source: {indianGridInfo.source} · Scope: {indianGridInfo.geographic_scope} · Method: {indianGridInfo.methodology}</small></div></div>}<div className="field full-field transport-toggle"><label className="switch-label"><input type="checkbox" checked={transport} onChange={e=>setTransport(e.target.checked)}/> Include transportation stage</label></div>{transport&&<><Field label="Transport distance" suffix="km"><input type="number" min="0" value={distance} onChange={e=>setDistance(e.target.value)}/></Field><Field label="Transport factor" suffix="kg CO₂e/t-km"><input type="number" min="0" step="any" value={transportEf} onChange={e=>setTransportEf(e.target.value)}/></Field></>}</div><div className="formula-callout"><div className="formula-icon"><Calculator size={18}/></div><div><b>Calculation method</b><span>Raw material = quantity × selected factor (mass-based factors only). Electricity factor & consumption are auto-selected from verified manufacturer/facility records or the documented Indian grid average; missing kWh/kg is never invented.</span></div></div><button className="btn primary calculate-btn" disabled={!factorName||!(Number(qty)>0)||busy} onClick={run}>{busy?<RefreshCw className="spin" size={16}/>:<Calculator size={16}/>} Calculate footprint</button>{error&&<div className="error-box"><AlertTriangle size={16}/>{error}</div>}</section>
  <section className="panel result-panel"><PageTitle kicker="CALCULATION OUTPUT" title="Environmental result" desc="The result is generated from the selected workbook factor and input parameters."/>{result?<><div className="result-highlight"><span>ESTIMATED REPORTED IMPACT</span><strong>{money(result.total_kgco2e)}</strong><small>See selected factor basis (CO₂ or CO₂e)</small></div><div className="result-breakdown"><div><span>Raw material (selected factor basis)</span><b>{money(result.raw_material_kgco2e)}</b></div><div><span>Manufacturing ({result.manufacturing_status||'grid basis'})</span><b>{result.manufacturing_kgco2e===null?'Unavailable (kWh/kg missing)':money(result.manufacturing_kgco2e)}</b></div><div><span>Transportation (entered factor basis)</span><b>{money(result.transport_kgco2e)}</b></div><div><span>Intensity (reported basis)</span><b>{money(result.intensity_kgco2e_per_kg)}</b></div></div><div className="selected-factor"><span>SELECTED FACTOR & ELECTRICITY</span><b>{result.factor.name}</b><small>{result.factor.value} {result.factor.unit} · {result.boundary}</small>{result.electricity_selection&&<small style={{display:'block',marginTop:4}}>Electricity: {result.electricity_selection.grid_ef_kg_per_kwh} kg CO₂/kWh ({result.electricity_selection.grid_ef_source})</small>}</div><div className="note-box warning"><AlertTriangle size={17}/><span>{result.disclaimer}</span></div><button className="btn secondary full" onClick={()=>{const blob=new Blob([JSON.stringify(result,null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='belyy-prizrak-calculation.json';a.click();URL.revokeObjectURL(URL.createObjectURL(blob))}}><Download size={16}/> Export calculation record</button></>:<div className="empty-result"><div className="empty-result-icon"><ChartNoAxesCombined size={30}/></div><h3>Your result will appear here</h3><p>Choose a material, select an emission factor and enter the quantity to calculate an indicative footprint.</p><div className="empty-mini"><span>01 · Material factor</span><span>02 · Activity quantity</span><span>03 · Auto electricity</span></div></div>}</section></div>
}
function Field({label,suffix,children}){return <div className="field"><label>{label}</label><div className="input-suffix">{children}{suffix&&<span>{suffix}</span>}</div></div>}
function Industry({rows,insights,materials=[]}){
 const [selected,setSelected]=useState('Steel'); const [search,setSearch]=useState('');
 const canonical=m=>m==='Aluminium (Wheel)'?'Aluminium':m;
 const selectedData=materials.find(m=>canonical(m.name)===selected);
 const meta=(insights.materials||[]).find(m=>canonical(m.name)===selected)||{};
 const normalize=r=>({...r,material:canonical(r.material),facility:r.facility||r.location||'',capacity:r.capacity??(r.capacity_mtpa!==undefined&&r.capacity_mtpa!==null?`${r.capacity_mtpa} MTPA`:''),category:r.category||r.route||'',evidence:r.evidence||r.source||'',period:r.period||r.reporting_period||''});
 const all=[...(insights.industry||[]),...(rows||[])].map(normalize);
 const unique=all.filter((r,i,a)=>a.findIndex(x=>x.material===r.material&&x.company===r.company&&x.facility===r.facility)===i);
 const shown=unique.filter(r=>r.material===selected&&(String(r.company)+' '+String(r.facility)+' '+String(r.capacity)+' '+String(r.category)+' '+String(r.production)).toLowerCase().includes(search.toLowerCase()));
 const gwpRows=(insights.gwp_comparison||[]).filter(r=>canonical(r.material)===selected);
 const stageRows=meta.stages||[];
 const factorCount=selectedData?.factors?.length||0;
 const scenarioCount=selectedData?.wheel_details?.scenarios?.length||0;
 const routeCount=selectedData?.steel_details?.production_routes?.length||0;
 const evidenceMetrics=[{metric:'Emission-factor options',value:factorCount},{metric:'GWP pathways',value:gwpRows.length},{metric:'LCI stage records',value:stageRows.length},{metric:'Industry references',value:shown.length},{metric:'Component scenarios',value:scenarioCount},{metric:'Production routes',value:routeCount}].filter(x=>x.value>0);
 const parseCapacity=value=>{const match=String(value||'').replace(/,/g,'').match(/(?:~|approx\.?\s*)?([0-9]+(?:\.[0-9]+)?)\s*(MTPA|KTPA|GWh\/yr|GWh|TPA|MT|KT)\b/i);return match?{value:Number(match[1]),unit:match[2].toUpperCase()}:null;};
 const capacityRows=shown.map(r=>({...r,parsed:parseCapacity(r.capacity)})).filter(r=>r.parsed);
 const units=[...new Set(capacityRows.map(r=>r.parsed.unit))];
 const comparableCapacity=capacityRows.length>1&&units.length===1?capacityRows.map(r=>({...r,chartValue:r.parsed.value})):[];
 const shareRows=shown.filter(r=>typeof r.market_share_pct==='number');
 const materialTabs=['Steel','Aluminium','Copper','Graphite','Lithium','Plastic','Rubber'];
 return <div className="panel"><PageTitle kicker="INDIAN INDUSTRY EVIDENCE" title="Producer & supply-chain landscape" desc="Explore company references, material supply-chain evidence and reported capacity. Evidence volume is not market share; only comparable source-provided percentages are plotted as market share."/>
  <div className="material-tabs">{materialTabs.map(m=><button key={m} className={selected===m?'material-tab selected':'material-tab'} onClick={()=>{setSelected(m);setSearch('')}}>{m}</button>)}</div>
  <div className="industry-summary"><div><Factory/><b>{shown.length}</b><span>industry references</span></div><div><Database/><b>{factorCount||gwpRows.length}</b><span>material factor records</span></div><div><ShieldCheck/><b>{stageRows.length+scenarioCount+routeCount}</b><span>process / scenario records</span></div></div>
  <div className="panel-subsection"><PageTitle kicker="VISUAL RESEARCH COVERAGE" title={`${selected} evidence profile`} desc="A consistent visual for every material, based on counts of records actually present in the loaded research datasets. These are evidence counts, not emission values or market shares."/><div className="chart-wrap" style={{height:Math.max(260,evidenceMetrics.length*54)}}><ResponsiveContainer width="100%" height="100%"><BarChart data={evidenceMetrics} layout="vertical" margin={{left:8,right:28,top:8,bottom:8}}><CartesianGrid strokeDasharray="3 3" horizontal={false}/><XAxis type="number" allowDecimals={false}/><YAxis type="category" dataKey="metric" width={175} tick={{fontSize:10}}/><Tooltip formatter={v=>[`${v} records`,'Evidence count']}/><Bar dataKey="value" fill="#3B8FF3" radius={[0,6,6,0]} maxBarSize={26}/></BarChart></ResponsiveContainer></div><div className="note-box"><Info size={16}/><span>For materials without company-level records, the profile still visualizes their available emission-factor, lifecycle-inventory and component-scenario evidence. Missing company data is not shown as zero market share.</span></div></div>
  <div className="table-toolbar"><div><h3>{selected} industry references</h3><p>Figures remain in their reported units and reporting periods.</p></div><div className="searchbox"><Search size={15}/><input value={search} onChange={e=>setSearch(e.target.value)} placeholder="Search company or facility"/></div></div>
  {shareRows.length>0&&<div className="panel-subsection"><PageTitle kicker="COMPARABLE MARKET DATA" title="Reported market-share evidence" desc="Only source-provided percentages with a matching material definition are included."/><div className="chart-wrap" style={{height:Math.max(250,shareRows.length*48)}}><ResponsiveContainer width="100%" height="100%"><BarChart data={shareRows} layout="vertical" margin={{left:8,right:25,top:5,bottom:5}}><CartesianGrid strokeDasharray="3 3" horizontal={false}/><XAxis type="number" unit="%" domain={[0,100]}/><YAxis type="category" dataKey="company" width={150} tick={{fontSize:10}}/><Tooltip formatter={v=>[v+'%','Reported share']}/><Bar dataKey="market_share_pct" fill="#3B8FF3" radius={[0,6,6,0]}/></BarChart></ResponsiveContainer></div></div>}
  {comparableCapacity.length>0&&<div className="panel-subsection"><PageTitle kicker="REPORTED SCALE" title="Published capacity comparison" desc={'Same-unit capacity references only ('+units[0]+'). This is capacity, not market share or production share.'}/><div className="chart-wrap" style={{height:Math.max(250,comparableCapacity.length*54)}}><ResponsiveContainer width="100%" height="100%"><BarChart data={comparableCapacity} layout="vertical" margin={{left:8,right:24,top:5,bottom:5}}><CartesianGrid strokeDasharray="3 3" horizontal={false}/><XAxis type="number" unit={' '+units[0]}/><YAxis type="category" dataKey="company" width={145} tick={{fontSize:10}}/><Tooltip formatter={v=>[v+' '+units[0],'Published capacity']}/><Bar dataKey="chartValue" fill="#F29F67" radius={[0,6,6,0]}/></BarChart></ResponsiveContainer></div></div>}
  {shown.length?<div className="industry-cards">{shown.map((r,i)=><div className="industry-card" key={i}><div className="industry-card-top"><div className="industry-logo"><Factory size={20}/></div><span className="quality-pill">{selected}</span></div><h3>{r.company}</h3><div className="industry-meta"><span>FACILITY / LOCATION</span><b>{r.facility||'Not specified'}</b></div><div className="industry-meta"><span>CAPACITY / SCALE</span><b>{r.capacity||'Not found in dataset'}</b></div>{r.production&&<div className="industry-meta"><span>PRODUCTION / OUTPUT</span><b>{r.production}</b></div>}<div className="industry-meta"><span>REPORTING PERIOD</span><b>{r.period||'Not specified'}</b></div><div className="industry-source"><FileText size={14}/> {r.evidence||'Research register reference'}</div><small className="industry-caveat">{r.nature||r.category}</small></div>)}</div>:<div className="empty-state">No company-level references were extracted for {selected}. Its research evidence profile above remains visible; this is a data gap, not evidence of zero supply or zero market share.</div>}
  <div className="note-box warning"><Info size={17}/><span>Weighted-average emission intensity requires company-level emission factors and matching production weights for the same product, year and system boundary. Capacity, national route mix and company presence are not substitutes for market share. No percentage is inferred where those inputs are missing.</span></div>
 </div>
}
function MapPinIcon(){return <Factory/>}
function Reports({authToken,authUser,onAuthSuccess,onOpenSignIn}){
 const [file,setFile]=useState(null);const [status,setStatus]=useState('');const [busy,setBusy]=useState(false);const [preview,setPreview]=useState(null);const [queue,setQueue]=useState([]);
 const headers=authToken?{Authorization:'Bearer '+authToken}:{};
 const refresh=()=>{if(!authToken)return;fetch(API+'/api/reports',{headers}).then(r=>r.ok?r.json():[]).then(setQueue).catch(()=>setQueue([]))};
 useEffect(()=>{refresh()},[authToken]);

 if(!authToken||!authUser){
  return <div className="panel" style={{maxWidth:520,margin:'20px auto',textAlign:'center'}}>
   <div className="eyebrow">AUTHENTICATION REQUIRED</div>
   <h2>Sign in to access Report Updation Engine</h2>
   <p style={{fontSize:12,color:'#56645b',marginBottom:16}}>Role-based access control protects source submissions and dataset approvals. Please sign in with your assigned Government, Company, Academic Researcher, or Administrator account.</p>
   <button className="btn primary" onClick={onOpenSignIn}><LogIn size={15}/> Sign In to Continue</button>
  </div>;
 }

 const canUpload=['Company','Academic Researcher','Administrator'].includes(authUser.role);
 const isAdmin=authUser.role==='Administrator';
 const upload=async()=>{if(!file)return;setBusy(true);setStatus('Uploading and extracting preview…');try{const fd=new FormData();fd.append('file',file);const r=await fetch(API+'/api/reports/upload',{method:'POST',headers,body:fd});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Upload failed');setStatus(`${d.filename} · ${d.status}. ${d.message}`);setPreview(d.preview);setFile(null);refresh()}catch(e){setStatus(e.message)}finally{setBusy(false)}};
 const approve=async id=>{try{const r=await fetch(API+'/api/reports/'+encodeURIComponent(id)+'/approve',{method:'POST',headers});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Approval failed');setStatus(d.message);refresh()}catch(e){setStatus(e.message)}};
 const reject=async id=>{const reason=window.prompt('Enter rejection / correction reason:','Corrections requested by administrator');if(!reason)return;try{const r=await fetch(API+'/api/reports/'+encodeURIComponent(id)+'/reject',{method:'POST',headers:{...headers,'Content-Type':'application/json'},body:JSON.stringify({reason})});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Rejection failed');setStatus(d.message);refresh()}catch(e){setStatus(e.message)}};
 return <div className="reports-layout"><section className="panel"><PageTitle kicker={`SOURCE INGESTION · ${authUser.role.toUpperCase()}`} title="Report updation engine" desc="Upload a source document, inspect extracted content and track human review decisions. Core datasets are never silently overwritten."/>{canUpload?<div className="upload-zone"><div className="upload-icon"><UploadCloud size={28}/></div><h3>Upload a source document</h3><p>Choose a PDF, Excel workbook, CSV, Word document, Markdown or text file.</p><label className="btn secondary file-picker">Browse files<input type="file" accept=".pdf,.docx,.xlsx,.xls,.csv,.txt,.md" onChange={e=>{setFile(e.target.files?.[0]||null);setPreview(null)}}/></label>{file&&<div className="selected-file"><FileText size={16}/><span>{file.name}</span><button onClick={()=>setFile(null)}><X size={15}/></button></div>}<button className="btn primary upload-submit" disabled={!file||busy} onClick={upload}>{busy?'Processing…':'Upload & extract preview'} <ArrowRight size={16}/></button>{status&&<div className="upload-status"><Info size={16}/>{status}</div>}</div>:<div className="note-box warning"><ShieldCheck size={17}/><span>Signed in as <b>Government</b>. Your role has read-only access to approved reports and methodology.</span></div>}
 {preview&&<div className="extraction-preview"><div className="eyebrow">EXTRACTED PREVIEW · NOT YET VERIFIED</div><b>{preview.type?.replaceAll('_',' ').toUpperCase()}</b>{preview.message&&<p>{preview.message}</p>}{preview.sheets?.map(sh=><div className="preview-table" key={sh.sheet}><strong>{sh.sheet}</strong><div className="table-scroll"><table><tbody>{sh.rows.map((r,i)=><tr key={i}>{r.map((v,j)=><td key={j}>{String(v??'')}</td>)}</tr>)}</tbody></table></div></div>)}{preview.rows&&<div className="table-scroll"><table><tbody>{preview.rows.map((r,i)=><tr key={i}>{r.map((v,j)=><td key={j}>{v}</td>)}</tr>)}</tbody></table></div>}{preview.pages?.map(p=><div className="preview-text" key={p.page}><b>Page {p.page}</b><p>{p.text||'No selectable text detected.'}</p></div>)}{preview.paragraphs&&<div className="preview-text">{preview.paragraphs.map((p,i)=><p key={i}>{p}</p>)}</div>}{preview.text&&<div className="preview-text"><p>{preview.text}</p></div>}</div>}
 <div className="supported-formats"><b>Supported formats</b><div>{['PDF','XLSX / XLS','CSV','DOCX','MD / TXT'].map(x=><span key={x}>{x}</span>)}</div></div></section>
 <section className="panel"><PageTitle kicker="DATA GOVERNANCE" title="Review queue" desc="Uploaded sources remain pending until an Administrator reviews the original document."/><div className="review-steps">{[{n:'01',title:'Upload & extract',desc:'Company or Academic Researcher submits source document.'},{n:'02',title:'Verify source',desc:'Administrator checks values, units, year and boundary.'},{n:'03',title:'Approve or reject',desc:'Administrator records decision in audit log.'},{n:'04',title:'Update dataset',desc:'Approved values are integrated in a controlled update.'}].map(s=><div className="review-step" key={s.n}><div>{s.n}</div><section><b>{s.title}</b><span>{s.desc}</span></section><CheckCircle2 size={17}/></div>)}</div><h3 className="subheading">Uploaded documents ({Array.isArray(queue)?queue.length:0})</h3>{Array.isArray(queue)&&queue.length?queue.map(q=><div className="queue-item" key={q.id}><div className="queue-file"><FileText size={16}/><div><b>{q.filename}</b><span>{q.status}{q.uploaded_by?` · by ${q.uploaded_by}`:''}</span>{q.review_note&&<small style={{display:'block',color:'#b91c1c'}}>{q.review_note}</small>}</div></div>{isAdmin&&String(q.status||'').includes('PENDING')&&<div style={{display:'flex',gap:6}}><button className="btn secondary" onClick={()=>approve(q.id)}>Approve <CheckCircle2 size={14}/></button><button className="btn secondary" onClick={()=>reject(q.id)}>Reject <X size={14}/></button></div>}</div>):<div className="empty-state">No documents in the review queue yet.</div>}<div className="note-box warning"><ShieldCheck size={17}/><span>Approval records an Administrator review decision only. It does not automatically overwrite material datasets.</span></div></section></div>
}

function SignInModal({apiUrl,onClose,onSuccess}){
 const [username,setUsername]=useState('');const [password,setPassword]=useState('');const [err,setErr]=useState('');const [busy,setBusy]=useState(false);
 const submit=async e=>{e.preventDefault();setBusy(true);setErr('');try{const r=await fetch(apiUrl+'/api/auth/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username,password})});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Sign in failed');onSuccess(d.access_token,d.user)}catch(ex){setErr(ex.message)}finally{setBusy(false)}};
 return <DismissibleModal open={true} onClose={onClose} eyebrow="AUTHENTICATION" title="Sign In" width="min(440px,100%)" closeOnBackdrop={true}><form onSubmit={submit}><p className="modal-intro">Sign in with your Green Auto India account (Government, Company, Academic Researcher, or Administrator).</p><div className="field" style={{marginBottom:12}}><label>Username</label><input required value={username} onChange={e=>setUsername(e.target.value)} placeholder="Enter username"/></div><div className="field" style={{marginBottom:14}}><label>Password</label><input required type="password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="Enter password"/></div>{err&&<div className="error-box" style={{marginBottom:12}}><AlertTriangle size={15}/>{err}</div>}<div style={{display:'flex',gap:10}}><button type="button" className="btn secondary" style={{flex:1}} onClick={onClose}>Cancel</button><button type="submit" className="btn primary" style={{flex:2}} disabled={busy}>{busy?'Signing in…':'Sign In'}</button></div></form></DismissibleModal>;
}

function ChangePasswordModal({apiUrl,token,mandatory,onClose,onUpdated}){
 const [cur,setCur]=useState('');const [next,setNext]=useState('');const [err,setErr]=useState('');const [busy,setBusy]=useState(false);
 const submit=async e=>{e.preventDefault();setBusy(true);setErr('');try{const r=await fetch(apiUrl+'/api/auth/change-password',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+token},body:JSON.stringify({current_password:cur,new_password:next})});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Failed to update password');onUpdated(d.access_token)}catch(ex){setErr(ex.message)}finally{setBusy(false)}};
 return <DismissibleModal open={true} onClose={onClose} eyebrow="SECURITY" title={mandatory?'Password Change Required':'Change Password'} width="min(440px,100%)" closeOnBackdrop={!mandatory}><form onSubmit={submit}><p className="modal-intro">{mandatory?'For security, you must change your temporary initial password before continuing.':'Enter your current password and choose a new password (min 8 characters).'}</p><div className="field" style={{marginBottom:12}}><label>Current password</label><input required type="password" value={cur} onChange={e=>setCur(e.target.value)}/></div><div className="field" style={{marginBottom:14}}><label>New password (min 8 chars)</label><input required minLength={8} type="password" value={next} onChange={e=>setNext(e.target.value)}/></div>{err&&<div className="error-box" style={{marginBottom:12}}><AlertTriangle size={15}/>{err}</div>}<div style={{display:'flex',gap:10}}><button type="button" className="btn secondary" style={{flex:1}} onClick={onClose}>Cancel</button><button type="submit" className="btn primary" style={{flex:2}} disabled={busy}>{busy?'Updating…':'Update Password'}</button></div></form></DismissibleModal>;
}

createRoot(document.getElementById('root')).render(<ErrorBoundary fallbackTitle="Application Error"><App/></ErrorBoundary>);
