# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
from typing import Optional
import openpyxl, json, re, shutil, uuid, datetime, csv
from auth import (
    create_token,
    get_current_user,
    hash_password,
    require_roles,
    user_store,
    verify_password,
)
from database import db_manager, DatabaseUnavailableError
from repositories import ExcelLcaRepository, LcaRepository
from lca_data import INDIAN_GRID_EF_RECORD, load_all_data, build_overview_payload, build_insights, select_electricity_profile, val, wheel_scenario_calcs
from lca_engine import build_auto_pathways, calculate_pathway

ROOT = Path(__file__).parent
DATA = ROOT / 'data'

_STATE: dict = {
    'repository': None,
    'dataset': None,
    'materials': [],
    'overview': {'components': [], 'wheel_lca': {}, 'material_component_links': []},
    'insights': {},
    'comparator': None,
    'db_error': None,
    'data_source': 'mongodb',
}


def init_app_data(repository: LcaRepository | ExcelLcaRepository | None = None) -> None:
    """Load LCA dataset from MongoDB into memory, falling back to local Excel workbooks if MongoDB is unreachable."""
    data_source = 'mongodb'
    db_error = None
    if repository is None:
        try:
            db_manager.ping()
            repository = LcaRepository(db_manager.lca_records, db_manager.materials)
        except DatabaseUnavailableError as exc:
            db_error = str(exc)
            data_source = 'local_excel_fallback'
            repository = ExcelLcaRepository(DATA)
            print(f"[WARN] {db_error}. Falling back to local Excel workbooks in {DATA}.")
    try:
        dataset = load_all_data(repository)
        _STATE['repository'] = repository
        _STATE['dataset'] = dataset
        _STATE['materials'] = dataset['materials']
        _STATE['overview'] = build_overview_payload(dataset)
        _STATE['insights'] = build_insights(dataset)
        _STATE['comparator'] = build_auto_pathways(repository)
        _STATE['db_error'] = db_error
        _STATE['data_source'] = data_source
    except Exception as exc:
        _STATE['db_error'] = str(exc)
        _STATE['dataset'] = None
        _STATE['materials'] = []


def _require_ready():
    if _STATE['dataset'] is None:
        raise HTTPException(
            status_code=503,
            detail=_STATE['db_error'] or 'LCA dataset is not initialized.',
        )


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_app_data()
    user_store.initialize_accounts_once()
    yield
    db_manager.close()


app = FastAPI(title='Belyy Prizrak LCA API', version='0.2.0', lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])

class CalcRequest(BaseModel):
    material: str
    factor_name: str
    quantity_kg: float = Field(gt=0)
    include_transport: bool = False
    distance_km: float = Field(default=0, ge=0)
    transport_ef_kg_per_tkm: float = Field(default=0, ge=0)
    manufacturing_kwh_per_kg: Optional[float] = Field(default=None, ge=0)
    grid_ef_kg_per_kwh: Optional[float] = Field(default=None, ge=0)
    scenario: str = 'Baseline'

class WheelCalcRequest(BaseModel):
    scrap_blend: float = Field(default=0.0, ge=0.0, le=0.8)
    primary_ef_kg_per_kg: float = Field(default=17.06, gt=0)
    grid_ef_kg_per_kwh: float = Field(default=0.675, ge=0)
    eol_method: str = Field(default='cut_off')

class ComparatorCalcRequest(BaseModel):
    pathway_id: str = Field(default='custom_a')
    label: str = Field(default='Custom Path')
    config: dict = Field(default_factory=dict)


class LoginRequest(BaseModel):
    username: str
    password: str


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)


class AdminResetPasswordRequest(BaseModel):
    username: str
    new_password: str = Field(min_length=8)


class RejectReportRequest(BaseModel):
    reason: str = Field(default='Corrections requested by administrator')

@app.get('/api/health')
def health():
    if _STATE['dataset'] is None:
        raise HTTPException(
            status_code=503,
            detail={
                'status': 'unhealthy',
                'service': 'Belyy Prizrak LCA API',
                'database': 'unavailable',
                'error': _STATE['db_error'] or 'Dataset not loaded',
            },
        )
    payload = {
        'status': 'ok',
        'service': 'Belyy Prizrak LCA API',
        'database': 'connected' if _STATE.get('data_source') == 'mongodb' else _STATE.get('data_source', 'connected'),
        'materials_loaded': len(_STATE['materials']),
        'components_tracked': len(_STATE['overview'].get('components', [])),
    }
    if _STATE.get('db_error'):
        payload['warning'] = _STATE['db_error']
    return payload

@app.get('/api/materials')
def materials():
    _require_ready()
    return _STATE['materials']

@app.get('/api/overview')
def overview():
    _require_ready()
    return _STATE['overview']

@app.get('/api/components')
def components():
    _require_ready()
    return {
        'components': _STATE['overview'].get('components', []),
        'wheel_lca': _STATE['overview'].get('wheel_lca', {}),
        'material_component_links': _STATE['overview'].get('material_component_links', []),
    }

@app.get('/api/insights')
def insights():
    _require_ready()
    return _STATE['insights']


@app.get('/api/electricity-metadata')
def electricity_metadata():
    _require_ready()
    return {
        'indian_grid_ef': INDIAN_GRID_EF_RECORD,
        'material_profiles': {
            m['name']: select_electricity_profile(m) for m in _STATE['materials']
        },
    }

@app.get('/api/comparator')
def comparator():
    _require_ready()
    if _STATE.get('comparator') is None:
        _STATE['comparator'] = build_auto_pathways(_STATE['repository'])
    return _STATE['comparator']

@app.post('/api/comparator/calculate')
def comparator_calculate(req: ComparatorCalcRequest):
    _require_ready()
    return calculate_pathway(
        _STATE['repository'],
        req.config,
        pathway_id=req.pathway_id,
        label=req.label,
    )

@app.post('/api/data/reload')
def reload_data():
    repo = _STATE.get('repository')
    if repo is not None and hasattr(repo, 'reload'):
        repo.reload()
    init_app_data()
    _require_ready()
    return {
        'status': 'reloaded',
        'data_source': _STATE.get('data_source'),
        'materials_loaded': len(_STATE['materials']),
    }

@app.get('/api/industry')
def industry():
    _require_ready()
    rows=[]
    for m in _STATE['materials']:
        for r in m.get('supply_chain', []):
            name=str(r.get('Parameter_Name', r.get('Parameter name', '')))
            if any(x in name.lower() for x in ['capacity','producer','facility','production']):
                rows.append({
                    'company': name,
                    'route': r.get('Value',''),
                    'location': r.get('Geography','See source'),
                    'evidence': r.get('Source_ID', r.get('Source ID', m.get('file',''))),
                    'status': r.get('Data_Quality_Status', r.get('Data quality status','Workbook reference')),
                    'capacity_mtpa': r.get('Value') if 'capacity' in name.lower() else None,
                    'material': m.get('name','')
                })
    # Keep the known India ecosystem references visible; these are directory references, not verified supplier links.
    rows.extend([
      {'company':'Hindustan Copper Ltd','route':'Mining and beneficiation','location':'India operations','evidence':'Copper LCA workbook','status':'Dataset reference','material':'Copper'},
      {'company':'ONGC Petro additions Ltd','route':'Petrochemical feedstock and polymers','location':'Dahej, Gujarat','evidence':'Plastic LCA workbook','status':'Dataset reference','material':'Plastic'},
      {'company':'JK Tyre','route':'Tyre manufacturing','location':'India operations','evidence':'Rubber LCA workbook','status':'Dataset reference','material':'Rubber'},
      {'company':'PCBL','route':'Carbon black production','location':'India operations','evidence':'Rubber LCA workbook','status':'Dataset reference','material':'Rubber'},
    ])
    return rows

@app.post('/api/calculate')
def calculate(req: CalcRequest):
    _require_ready()
    material=next((m for m in _STATE['materials'] if m['name']==req.material or (req.material=='Aluminium (Wheel)' and m['name']=='Aluminium')),None)
    if not material: raise HTTPException(404,'Material not found in uploaded datasets')
    factor=next((f for f in material['factors'] if f['name']==req.factor_name),None)
    if not factor: raise HTTPException(404,'Emission factor not found. Select a factor from the material dataset.')
    unit_lower=str(factor.get('unit','')).lower().replace(' ','')
    # Only mass-normalised factors can be multiplied directly by a mass quantity.
    mass_basis=('/kg' in unit_lower or '/t' in unit_lower or '/tcs' in unit_lower or '/tfs' in unit_lower)
    if not mass_basis or any(bad in unit_lower for bad in ['kwh','vehicle-km','tonne-km','t-km','/km','litre','mj']):
        raise HTTPException(400, f"Selected factor uses unit '{factor.get('unit')}', which is not a direct mass-based material intensity.")
    elec_profile = select_electricity_profile(material, req.factor_name)
    resolved_grid_ef = req.grid_ef_kg_per_kwh if req.grid_ef_kg_per_kwh is not None else elec_profile['grid_ef']['value']
    resolved_kwh = req.manufacturing_kwh_per_kg if req.manufacturing_kwh_per_kg is not None else elec_profile['electricity_kwh_per_kg']
    basis=factor.get('gwp_basis','As reported')
    raw=req.quantity_kg*factor['value']
    manufacturing=(req.quantity_kg*resolved_kwh*resolved_grid_ef) if resolved_kwh is not None else 0.0
    transport=req.quantity_kg/1000*req.distance_km*req.transport_ef_kg_per_tkm if req.include_transport else 0
    total=raw+manufacturing+transport
    return {
        'material':material['name'],'factor':factor,'quantity_kg':req.quantity_kg,
        'raw_material_kgco2e':raw,
        'manufacturing_kgco2e':manufacturing if resolved_kwh is not None else None,
        'manufacturing_status':'Calculated' if resolved_kwh is not None else 'Data unavailable (electricity kWh/kg missing in dataset)',
        'transport_kgco2e':transport,
        'total_kgco2e':total,'intensity_kgco2e_per_kg':total/req.quantity_kg,'scenario':req.scenario,
        'gwp_basis':basis,
        'electricity_selection':{
            'grid_ef_kg_per_kwh': resolved_grid_ef,
            'grid_ef_tier': elec_profile['ef_tier'] if req.grid_ef_kg_per_kwh is None else 'user_override',
            'grid_ef_source': elec_profile['grid_ef']['source'] if req.grid_ef_kg_per_kwh is None else 'Manual override',
            'grid_ef_rationale': elec_profile['ef_rationale'],
            'electricity_kwh_per_kg': resolved_kwh,
            'electricity_consumption_source': elec_profile['electricity_consumption_source'] if req.manufacturing_kwh_per_kg is None else 'Manual override',
            'electricity_consumption_gap': elec_profile['electricity_consumption_gap'] if resolved_kwh is None else None,
        },
        'boundary':factor.get('boundary') or material.get('metadata', {}).get('system_boundary', 'See source'),
        'calculated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'disclaimer':'Exploratory calculation using the selected source factor and entered activity data. The result retains the selected factor basis; CO2-only and CO2e values are not interchangeable. Optional process inputs must use compatible gas basis, functional unit and boundary before the total is reported as a combined LCA result.'
    }

@app.post('/api/calculate/wheel')
def calculate_wheel(req: WheelCalcRequest):
    _require_ready()
    if req.eol_method not in {'cut_off', 'avoided_burden'}:
        raise HTTPException(400, "eol_method must be 'cut_off' or 'avoided_burden'")
    wheel=_STATE['dataset'].get('wheel')
    if not wheel: raise HTTPException(404,'Aluminium wheel dataset is not available')
    sheet_names=['02_SPECIFICATION','03_COMPONENT_BOM','05_RAW_MATERIAL_LCI','06_PROCESSING_LCI','07_TRANSPORT_LCI','08_EMISSION_FACTORS','09_USE_PHASE','10_RECYCLING_EOL']
    sheets=_STATE['repository'].get_all_sheets_for_material(sheet_names, source_workbook='aluminum_LCA_master_v2.xlsx')
    if not any(sheets.values()):
        raise HTTPException(404, 'Aluminium wheel records not found in MongoDB')
    calc=wheel_scenario_calcs(sheets,req.scrap_blend,req.grid_ef_kg_per_kwh,req.primary_ef_kg_per_kg)
    baseline=wheel_scenario_calcs(sheets,0.0,0.675)
    module_d=None
    if req.eol_method=='avoided_burden':
        # Workbook reports Module D separately; do not subtract it from A1-A5 or C1-C4.
        raw_rows=sheets['05_RAW_MATERIAL_LCI']
        primary=next((float(r['Value']) for r in raw_rows if 'Hindalco Primary' in str(r.get('Parameter name','')) and isinstance(r.get('Value'),(int,float))),17.06)
        secondary=next((float(r['Value']) for r in raw_rows if 'Secondary Recycled' in str(r.get('Parameter name','')) and isinstance(r.get('Value'),(int,float))),0.5)
        eol_rows=sheets['10_RECYCLING_EOL']
        recovery=next((float(r['Value']) for r in eol_rows if 'Collection / Recovery' in str(r.get('Parameter name','')) and isinstance(r.get('Value'),(int,float))),0.9)
        yield_rate=next((float(r['Value']) for r in eol_rows if 'Remelt Yield' in str(r.get('Parameter name','')) and isinstance(r.get('Value'),(int,float))),0.92)
        module_d=-(calc['mass_kg']*recovery*yield_rate*(primary-secondary)*(1-req.scrap_blend))
    return {
        'component':'Cast Aluminium Alloy Wheel Rims (4-rim provisional reference vehicle)',
        'functional_unit':'4 finished A356.2 alloy rims (10.5 kg each) per provisional EV reference vehicle',
        'inputs':{'wheel_mass_kg':10.5,'wheel_quantity':4,'total_finished_mass_kg':calc['mass_kg'],
                  'ingot_required_kg':calc['gross_kg'],'scrap_blend_pct':round(req.scrap_blend*100,1),
                  'primary_ef_kgco2e_per_kg':req.primary_ef_kg_per_kg,'grid_ef_kg_per_kwh':req.grid_ef_kg_per_kwh,
                  'eol_method':'Cut-off; Module D shown separately' if module_d is not None else 'Cut-off'},
        'stages':{'raw_material_kgco2e':round(calc['raw'],4),'inbound_transport_kgco2e':round(calc['a2'],4),
                  'manufacturing_kgco2e':round(calc['a3'],4),'oem_transport_kgco2e':round(calc['a4'],4),
                  'assembly_kgco2e':round(calc['a5'],4),'use_phase_kgco2':round(calc['b'],4),
                  'end_of_life_kgco2e':round(calc['c'],4),'cradle_to_gate_kgco2e':round(calc['ctg'],4),
                  'cradle_to_grave_mixed_basis':round(calc['ctgr'],4),'module_d_separate_kgco2e':round(module_d,4) if module_d is not None else None},
        'baseline_cradle_to_gate_kgco2e':round(baseline['ctg'],4),
        'reduction_vs_baseline_pct':round((baseline['ctg']-calc['ctg'])/baseline['ctg']*100,2) if baseline['ctg'] else None,
        'use_phase_note':'Workbook use-phase result is reported as kg CO2 (not CO2e); it is displayed separately and must not be combined with CO2e stages without a common GWP basis.',
        'source':'MongoDB (green_auto_lca / aluminum_LCA_master_v2.xlsx); calculation steps independently evaluated from stored input sheets. Formula cells with external references are not read from blank cached results.'
    }

def extract_preview(path: Path, suffix: str):
    try:
        if suffix in {'.xlsx', '.xls'}:
            wb=openpyxl.load_workbook(path, data_only=True, read_only=True)
            previews=[]
            for ws in wb.worksheets[:3]:
                rows=[]
                for row in ws.iter_rows(min_row=1, max_row=8, values_only=True):
                    rows.append([val(x) for x in row[:10]])
                previews.append({'sheet':ws.title,'rows':rows})
            wb.close()
            return {'type':'spreadsheet_preview','sheets':previews}
        if suffix == '.csv':
            with path.open('r',encoding='utf-8-sig',errors='replace',newline='') as f:
                return {'type':'csv_preview','rows':list(csv.reader(f))[:10]}
        if suffix == '.pdf':
            import fitz
            doc=fitz.open(path)
            return {'type':'pdf_text_preview','pages':[{'page':i+1,'text':doc[i].get_text()[:2500]} for i in range(min(3,len(doc)))]}
        if suffix == '.docx':
            from docx import Document
            doc=Document(path)
            return {'type':'docx_text_preview','paragraphs':[p.text for p in doc.paragraphs[:20] if p.text.strip()]}
        if suffix in {'.txt','.md'}:
            return {'type':'text_preview','text':path.read_text(encoding='utf-8',errors='replace')[:6000]}
    except Exception as e:
        return {'type':'extraction_error','message':str(e)}
    return {'type':'preview_unavailable','message':'File stored; preview extraction is not supported for this format.'}

@app.post('/api/auth/login')
def auth_login(req: LoginRequest):
    user = user_store.get_user(req.username.strip())
    if not user or not verify_password(req.password, user.get('password_hash', '')):
        raise HTTPException(status_code=401, detail='Invalid username or password.')
    token = create_token(user)
    user_store.log_audit('USER_LOGIN', user['username'], details=f"Role: {user['role']}")
    return {
        'access_token': token,
        'token_type': 'bearer',
        'user': {
            'username': user['username'],
            'role': user['role'],
            'display_name': user.get('display_name', user['username']),
            'org': user.get('org', ''),
            'must_change_password': bool(user.get('must_change_password', False)),
        },
    }


@app.get('/api/auth/me')
def auth_me(user: dict = Depends(get_current_user)):
    stored = user_store.get_user(user['sub'])
    if not stored:
        raise HTTPException(status_code=401, detail='User account not found.')
    return {
        'username': stored['username'],
        'role': stored['role'],
        'display_name': stored.get('display_name', stored['username']),
        'org': stored.get('org', ''),
        'must_change_password': bool(stored.get('must_change_password', False)),
    }


@app.post('/api/auth/change-password')
def auth_change_password(req: ChangePasswordRequest, user: dict = Depends(get_current_user)):
    stored = user_store.get_user(user['sub'])
    if not stored or not verify_password(req.current_password, stored.get('password_hash', '')):
        raise HTTPException(status_code=400, detail='Current password is incorrect.')
    stored['password_hash'] = hash_password(req.new_password)
    stored['must_change_password'] = False
    stored['updated_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    user_store.upsert_user(stored)
    user_store.log_audit('PASSWORD_CHANGED', stored['username'])
    new_token = create_token(stored)
    return {'status': 'ok', 'message': 'Password updated successfully.', 'access_token': new_token}


@app.get('/api/auth/admin/users')
def admin_list_users(user: dict = Depends(require_roles('Administrator'))):
    return {'users': user_store.list_users(), 'storage_mode': user_store.storage_mode}


@app.get('/api/auth/admin/audit-logs')
def admin_audit_logs(user: dict = Depends(require_roles('Administrator'))):
    return {'logs': user_store.get_audit_logs()}


@app.post('/api/auth/admin/reset-password')
def admin_reset_password(req: AdminResetPasswordRequest, user: dict = Depends(require_roles('Administrator'))):
    target = user_store.get_user(req.username.strip())
    if not target:
        raise HTTPException(status_code=404, detail='Target user not found.')
    target['password_hash'] = hash_password(req.new_password)
    target['must_change_password'] = True
    target['updated_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    user_store.upsert_user(target)
    user_store.log_audit('ADMIN_PASSWORD_RESET', user['sub'], target=target['username'])
    return {'status': 'ok', 'message': f"Temporary password set for {target['username']}; change required on next login."}


@app.get('/api/reports')
def list_reports(user: dict = Depends(get_current_user)):
    queue=DATA/'review_queue'; registry=queue/'review_status.json'
    statuses=json.loads(registry.read_text()) if registry.exists() else {}
    items=[]
    if queue.exists():
        for p in queue.iterdir():
            if p.is_file() and p.name!='review_status.json':
                meta = statuses.get(p.name)
                if isinstance(meta, str):
                    meta = {'status': meta, 'uploaded_by': 'legacy'}
                elif not isinstance(meta, dict):
                    meta = {'status': 'PENDING HUMAN REVIEW', 'uploaded_by': 'unknown'}
                st = meta.get('status', 'PENDING HUMAN REVIEW')
                if user.get('role') != 'Administrator' and 'APPROVED' not in st and meta.get('uploaded_by') != user.get('sub'):
                    continue
                items.append({
                    'id': p.name,
                    'filename': p.name.split('_',1)[-1],
                    'status': st,
                    'uploaded_by': meta.get('uploaded_by', 'unknown'),
                    'uploaded_role': meta.get('uploaded_role', ''),
                    'review_note': meta.get('review_note', ''),
                })
    return items

@app.post('/api/reports/{report_id}/approve')
def approve_report(report_id: str, user: dict = Depends(require_roles('Administrator'))):
    queue=DATA/'review_queue'; path=queue/report_id
    if not path.exists() or not path.is_file(): raise HTTPException(404,'Report not found')
    registry=queue/'review_status.json'; statuses=json.loads(registry.read_text()) if registry.exists() else {}
    prev = statuses.get(report_id, {})
    if isinstance(prev, str): prev = {'status': prev}
    prev['status'] = 'REVIEWED / APPROVED FOR MANUAL DATA INTEGRATION'
    prev['reviewed_by'] = user['sub']
    prev['reviewed_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    statuses[report_id] = prev
    registry.write_text(json.dumps(statuses,indent=2))
    user_store.log_audit('REPORT_APPROVED', user['sub'], target=report_id)
    return {'id':report_id,'status':prev['status'],'message':'Review status recorded by Administrator. Core material datasets were not modified.'}


@app.post('/api/reports/{report_id}/reject')
def reject_report(report_id: str, req: RejectReportRequest, user: dict = Depends(require_roles('Administrator'))):
    queue=DATA/'review_queue'; path=queue/report_id
    if not path.exists() or not path.is_file(): raise HTTPException(404,'Report not found')
    registry=queue/'review_status.json'; statuses=json.loads(registry.read_text()) if registry.exists() else {}
    prev = statuses.get(report_id, {})
    if isinstance(prev, str): prev = {'status': prev}
    prev['status'] = 'REJECTED / CORRECTIONS REQUESTED'
    prev['review_note'] = req.reason
    prev['reviewed_by'] = user['sub']
    prev['reviewed_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    statuses[report_id] = prev
    registry.write_text(json.dumps(statuses,indent=2))
    user_store.log_audit('REPORT_REJECTED', user['sub'], target=report_id, details=req.reason)
    return {'id':report_id,'status':prev['status'],'message':'Submission rejected / corrections requested.'}


@app.post('/api/reports/upload')
async def upload_report(
    file: UploadFile = File(...),
    user: dict = Depends(get_current_user),
):

    allowed={'.pdf','.docx','.xlsx','.xls','.csv','.txt','.md'}
    suffix=Path(file.filename).suffix.lower()
    if suffix not in allowed: raise HTTPException(400,'Supported formats: PDF, DOCX, XLSX, XLS, CSV, TXT, MD')
    dest=DATA/'review_queue'; dest.mkdir(exist_ok=True)
    safe=f"{uuid.uuid4().hex[:8]}_{Path(file.filename).name}"
    out=dest/safe
    with out.open('wb') as f: shutil.copyfileobj(file.file,f)
    registry=dest/'review_status.json'; statuses=json.loads(registry.read_text()) if registry.exists() else {}
    statuses[safe] = {
        'status': 'UPLOADED — PENDING HUMAN REVIEW',
        'uploaded_by': user['sub'],
        'uploaded_role': user['role'],
        'uploaded_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    registry.write_text(json.dumps(statuses,indent=2))
    user_store.log_audit('REPORT_UPLOADED', user['sub'], target=safe, details=file.filename)
    preview=extract_preview(out,suffix)
    return {'id':safe,'filename':file.filename,'status':'UPLOADED — PENDING HUMAN REVIEW','message':'File stored in review queue. Extracted preview requires human verification; no dataset values have been changed automatically.','preview':preview}
