from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
from typing import Optional
import openpyxl, json, re, shutil, uuid, datetime, csv
from lca_data import load_all_data, build_overview_payload, val

ROOT = Path(__file__).parent
DATA = ROOT / 'data'
app = FastAPI(title='Belyy Prizrak LCA API', version='0.2.0')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])

DATASET = load_all_data()
MATERIALS = DATASET['materials']
OVERVIEW = build_overview_payload(DATASET)

class CalcRequest(BaseModel):
    material: str
    factor_name: str
    quantity_kg: float = Field(gt=0)
    include_transport: bool = False
    distance_km: float = Field(default=0, ge=0)
    transport_ef_kg_per_tkm: float = Field(default=0, ge=0)
    manufacturing_kwh_per_kg: float = Field(default=0, ge=0)
    grid_ef_kg_per_kwh: float = Field(default=0.675, ge=0)
    scenario: str = 'Baseline'

class WheelCalcRequest(BaseModel):
    scrap_blend: float = Field(default=0.0, ge=0.0, le=0.8)
    primary_ef_kg_per_kg: float = Field(default=20.5, gt=0)
    grid_ef_kg_per_kwh: float = Field(default=0.727, ge=0)
    eol_method: str = Field(default='cut_off')

@app.get('/api/health')
def health():
    return {
        'status': 'ok',
        'service': 'Belyy Prizrak LCA API',
        'materials_loaded': len(MATERIALS),
        'components_tracked': len(OVERVIEW.get('components', [])),
    }

@app.get('/api/materials')
def materials():
    return MATERIALS

@app.get('/api/overview')
def overview():
    return OVERVIEW

@app.get('/api/components')
def components():
    return {
        'components': OVERVIEW.get('components', []),
        'wheel_lca': OVERVIEW.get('wheel_lca', {}),
        'material_component_links': OVERVIEW.get('material_component_links', []),
    }

@app.get('/api/insights')
def insights():
    path = DATA / 'insights.json'
    if not path.exists():
        return {'materials': [], 'gwp_comparison': [], 'stage_data': [], 'tyre_composition': [], 'industry': [], 'notes': []}
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(500, f'Unable to load research insights: {exc}')

@app.get('/api/industry')
def industry():
    steel_producers = []
    steel = DATASET.get('steel') or {}
    for p in steel.get('steel_details', {}).get('producers', []):
        steel_producers.append({
            'company': p.get('Company_Name', ''),
            'route': p.get('Production_Route', ''),
            'location': f"{p.get('Facility_Location', '')} ({p.get('State_Country', '')})".strip(),
            'evidence': f"steel_LCA_master.xlsx · {p.get('Reporting_Period', '')}",
            'status': 'Workbook reference',
            'capacity_mtpa': p.get('Installed_Capacity_MTPA'),
            'automotive_capability': p.get('Automotive_Grade_Capability'),
            'material': 'Steel',
        })
    other_producers = [
      {'company':'Hindustan Copper Ltd','route':'Mining and beneficiation','location':'Malanjkhand, Khetri, Indian Copper Complex','evidence':'Copper LCA workbook','status':'Dataset reference','material':'Copper'},
      {'company':'ONGC Petro additions Ltd','route':'Petrochemical feedstock and polymers','location':'Dahej, Gujarat','evidence':'Plastic LCA workbook','status':'Dataset reference','material':'Plastic'},
      {'company':'JK Tyre','route':'Tyre manufacturing','location':'India operations','evidence':'Rubber LCA workbook','status':'Dataset reference','material':'Rubber'},
      {'company':'PCBL','route':'Carbon black production','location':'India operations','evidence':'Rubber LCA workbook','status':'Dataset reference','material':'Rubber'},
    ]
    return steel_producers + other_producers

@app.post('/api/calculate')
def calculate(req: CalcRequest):
    material=next((m for m in MATERIALS if m['name']==req.material),None)
    if not material: raise HTTPException(404,'Material not found in uploaded datasets')
    factor=next((f for f in material['factors'] if f['name']==req.factor_name),None)
    if not factor: raise HTTPException(404,'Emission factor not found. Select a factor from the material dataset.')
    unit_lower = str(factor.get('unit', '')).lower()
    if any(bad in unit_lower for bad in ['kwh', 'vehicle-km', 'tonne-km', 't-km', 'litre', 'mj']):
        raise HTTPException(400, f"Selected factor uses unit '{factor.get('unit')}', which cannot be multiplied directly by material mass (kg). Select a mass-based material factor.")
    raw=req.quantity_kg*factor['value']
    manufacturing=req.quantity_kg*req.manufacturing_kwh_per_kg*req.grid_ef_kg_per_kwh
    transport=req.quantity_kg/1000*req.distance_km*req.transport_ef_kg_per_tkm if req.include_transport else 0
    total=raw+manufacturing+transport
    return {
        'material':req.material,
        'factor':factor,
        'quantity_kg':req.quantity_kg,
        'raw_material_kgco2e':raw,
        'manufacturing_kgco2e':manufacturing,
        'transport_kgco2e':transport,
        'total_kgco2e':total,
        'intensity_kgco2e_per_kg':total/req.quantity_kg,
        'scenario':req.scenario,
        'boundary': factor.get('boundary') or material.get('metadata', {}).get('system_boundary', 'See source'),
        'calculated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'disclaimer':'Exploratory estimate using the selected dataset factor and user inputs. Review system boundaries, functional units (e.g. crude steel tcs vs finished coil tfs), source quality, and missing data before reporting as a verified LCA result.'
    }

@app.post('/api/calculate/wheel')
def calculate_wheel(req: WheelCalcRequest):
    wheel_mass = 10.5
    ingot_mass = 11.34  # 10.5 kg * 1.08 net foundry loss
    secondary_ef = 0.5
    raw_material = ingot_mass * ((1.0 - req.scrap_blend) * req.primary_ef_kg_per_kg + req.scrap_blend * secondary_ef)
    elec_kgco2e = wheel_mass * 4.0 * req.grid_ef_kg_per_kwh
    gas_kgco2e = wheel_mass * 5.86 * 0.0561
    manufacturing = elec_kgco2e + gas_kgco2e
    transport = 0.5450004 + 0.09035712 + 0.28035  # 0.91570752 kg CO2e
    cradle_to_gate = raw_material + manufacturing + transport

    eol_cutoff = 0.3592575
    if req.eol_method == 'avoided_burden':
        # Avoided-burden credit applies to primary displacement of recovered wheel (90% collection * 92% remelt yield)
        credit = -wheel_mass * 0.90 * 0.92 * (req.primary_ef_kg_per_kg - secondary_ef) * (1.0 - req.scrap_blend)
        stage5_eol = eol_cutoff + credit
        eol_label = 'Avoided Burden (Net substitution credit)'
    else:
        stage5_eol = eol_cutoff
        eol_label = 'Cut-off (100-0 recycled content)'

    cradle_to_grave = cradle_to_gate + stage5_eol
    baseline_ctg = 267.3715405
    reduction_pct = ((baseline_ctg - cradle_to_gate) / baseline_ctg) * 100.0

    return {
        'component': 'Cast Aluminium Alloy Wheel (15x6J A356.2)',
        'functional_unit': '1 finished wheel (10.5 kg)',
        'inputs': {
            'wheel_mass_kg': wheel_mass,
            'ingot_required_kg': ingot_mass,
            'scrap_blend_pct': round(req.scrap_blend * 100, 1),
            'primary_ef_kgco2e_per_kg': req.primary_ef_kg_per_kg,
            'secondary_ef_kgco2e_per_kg': secondary_ef,
            'grid_ef_kgco2_per_kwh': req.grid_ef_kg_per_kwh,
            'eol_method': eol_label,
        },
        'stages': {
            'raw_material_kgco2e': round(raw_material, 7),
            'manufacturing_kgco2e': round(manufacturing, 7),
            'transport_kgco2e': round(transport, 8),
            'cradle_to_gate_kgco2e': round(cradle_to_gate, 7),
            'stage5_eol_kgco2e': round(stage5_eol, 7),
            'cradle_to_grave_kgco2e': round(cradle_to_grave, 7),
        },
        'baseline_cradle_to_gate_kgco2e': baseline_ctg,
        'reduction_vs_baseline_pct': round(reduction_pct, 2),
        'use_phase_note': 'Stage 4 Use Phase (71.56 kg CO2e BEE CAFE II / 135.97 kg CO2e ORNL) is illustrative only and excluded from headline totals.',
        'source': 'wheel_LCA_master_v2.xlsx (NITI Aayog, Vedanta SDR, CEA v20, SSWL Mehsana, RONAL proxy)',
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

@app.get('/api/reports')
def list_reports():
    queue=DATA/'review_queue'; registry=queue/'review_status.json'
    statuses=json.loads(registry.read_text()) if registry.exists() else {}
    items=[]
    if queue.exists():
        for p in queue.iterdir():
            if p.is_file() and p.name!='review_status.json':
                items.append({'id':p.name,'filename':p.name.split('_',1)[-1],'status':statuses.get(p.name,'PENDING HUMAN REVIEW')})
    return items

@app.post('/api/reports/{report_id}/approve')
def approve_report(report_id: str):
    queue=DATA/'review_queue'; path=queue/report_id
    if not path.exists() or not path.is_file(): raise HTTPException(404,'Report not found')
    registry=queue/'review_status.json'; statuses=json.loads(registry.read_text()) if registry.exists() else {}
    statuses[report_id]='REVIEWED / APPROVED FOR MANUAL DATA INTEGRATION'
    registry.write_text(json.dumps(statuses,indent=2))
    return {'id':report_id,'status':statuses[report_id],'message':'Review status recorded. Core material datasets were not modified.'}

@app.post('/api/reports/upload')
async def upload_report(file: UploadFile = File(...)):

    allowed={'.pdf','.docx','.xlsx','.xls','.csv','.txt','.md'}
    suffix=Path(file.filename).suffix.lower()
    if suffix not in allowed: raise HTTPException(400,'Supported formats: PDF, DOCX, XLSX, XLS, CSV, TXT, MD')
    dest=DATA/'review_queue'; dest.mkdir(exist_ok=True)
    safe=f"{uuid.uuid4().hex[:8]}_{Path(file.filename).name}"
    out=dest/safe
    with out.open('wb') as f: shutil.copyfileobj(file.file,f)
    preview=extract_preview(out,suffix)
    return {'id':safe,'filename':file.filename,'status':'UPLOADED — PENDING HUMAN REVIEW','message':'File stored in review queue. Extracted preview requires human verification; no dataset values have been changed automatically.','preview':preview}
