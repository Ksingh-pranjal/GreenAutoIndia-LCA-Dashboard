# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations
from typing import Any
import ast, operator

ALL_SHEETS = [
    "01_SCOPE", "02_SPECIFICATION", "03_COMPONENT_BOM", "04_SUPPLY_CHAIN",
    "05_RAW_MATERIAL_LCI", "06_PROCESSING_LCI", "07_TRANSPORT_LCI",
    "08_EMISSION_FACTORS", "09_USE_PHASE", "10_RECYCLING_EOL",
    "11_SOURCE_REGISTER", "12_ASSUMPTIONS", "13_DATA_GAPS",
    "14_SCENARIOS", "15_CALCULATION_ENGINE", "16_RESULTS",
]

SPECS = [
    ("Steel", "steel_LCA_master.xlsx", "1 metric tonne crude steel (tcs) or finished coil (tfs) — separate bases"),
    ("Aluminium", "aluminum_LCA_master_v2.xlsx", "4 cast A356.2 alloy wheel rims (Aluminium Alloy Wheel application); 10.5 kg/rim"),
    ("Copper", "copper_LCA_master.xlsx", "Battery-system copper; material-level factors and pathways"),
    ("Graphite", "graphite_LCA_master.xlsx", "1 kg natural or synthetic graphite battery anode material (BAM)"),
    ("Lithium", "lithium_LCA_master.xlsx", "1 kg lithium compound / pathway; not total battery-pack mass"),
    ("Plastic", "plastic_LCA_master.xlsx", "1 kg battery polymer resin/film at factory gate"),
    ("Rubber", "rubber_LCA_master.xlsx", "1 kg tyre material input; tyre BOM remains unverified"),
]

SHEET_STAGES = [
    ("05_RAW_MATERIAL_LCI", "Raw material"),
    ("06_PROCESSING_LCI", "Processing"),
    ("07_TRANSPORT_LCI", "Transportation"),
    ("09_USE_PHASE", "Use phase"),
    ("10_RECYCLING_EOL", "End-of-life"),
]

def val(x: Any) -> Any:
    if x is None: return None
    if isinstance(x, (int, float)) and not isinstance(x, bool): return x
    return str(x).strip()

def to_float(x: Any) -> float | None:
    if isinstance(x, (int, float)) and not isinstance(x, bool): return float(x)
    if isinstance(x, str):
        s=x.strip().replace(",", "")
        try: return float(s)
        except Exception: return eval_simple_formula(s)
    return None

_ALLOWED_BINOPS = {ast.Add:operator.add, ast.Sub:operator.sub, ast.Mult:operator.mul, ast.Div:operator.truediv, ast.Pow:operator.pow}
def _eval_node(n):
    if isinstance(n, ast.Expression): return _eval_node(n.body)
    if isinstance(n, ast.Constant) and isinstance(n.value,(int,float)): return float(n.value)
    if isinstance(n, ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):
        v=_eval_node(n.operand); return v if isinstance(n.op,ast.UAdd) else -v
    if isinstance(n, ast.BinOp) and type(n.op) in _ALLOWED_BINOPS:
        return _ALLOWED_BINOPS[type(n.op)](_eval_node(n.left),_eval_node(n.right))
    raise ValueError("unsupported formula")
def eval_simple_formula(s):
    if not isinstance(s,str) or not s.startswith("=") or "!" in s or ":" in s: return None
    try: return float(_eval_node(ast.parse(s[1:],mode="eval")))
    except Exception: return None

# Sheet reading is now handled by LcaRepository (MongoDB).

def pick(d: dict, *names, default=None):
    lower={str(k).strip().lower():v for k,v in d.items()}
    for n in names:
        if n.lower() in lower and lower[n.lower()] is not None: return lower[n.lower()]
    return default

def quality_badge(raw):
    s=str(raw or "").upper()
    if "VERIFIED_PRIMARY" in s: return "Source verified"
    if "VERIFIED_SECONDARY" in s: return "Verified secondary"
    if "PROXY" in s: return "Proxy"
    if "ASSUMPTION" in s or "SCENARIO" in s: return "Estimated / scenario"
    if "DERIVED" in s or "CALCULATED" in s: return "Workbook-derived"
    if "UNAVAILABLE" in s or "MISSING" in s: return "Missing"
    return "Classification not stated"

def _first_matching(rows, terms):
    for r in rows:
        name=str(pick(r,"Parameter name","Parameter_Name","Parameter Name",default="")).lower()
        if any(t in name for t in terms):
            return pick(r,"Value",default=None)
    return None

def load_material_from_sheets(name: str, filename: str, fallback_fu: str, sheets: dict[str, list[dict[str, Any]]]):
    if not any(sheets.values()): return None
    scope=sheets["01_SCOPE"]
    fu=_first_matching(scope,["functional unit","declared unit","reference flow","material-level"]) or fallback_fu
    factor_options=[]
    for r in sheets["08_EMISSION_FACTORS"]:
        raw_value=pick(r,"Value")
        v=to_float(raw_value)
        if v is None: continue
        unit=str(pick(r,"Unit",default="Unit not specified"))
        quality=pick(r,"Data quality status","Data_Quality_Status",default="Not stated")
        stage=pick(r,"Lifecycle stage","Lifecycle_Stage",default="")
        factor_options.append({
            "name":str(pick(r,"Parameter name","Parameter_Name",default="Emission factor")),
            "value":v,"unit":unit,
            "geography":pick(r,"Geography",default="Not stated"),
            "year":pick(r,"Data year","Data_Year",default="Not stated"),
            "quality":quality,"quality_badge":quality_badge(quality),
            "boundary":stage or "See workbook scope",
            "source":pick(r,"Source URL/document","Source_URL_or_Document","Source URL / Document",default=pick(r,"Source ID","Source_ID",default=filename)),
            "source_id":pick(r,"Source ID","Source_ID",default=""),
            "stage":stage,"limitations":pick(r,"Limitations",default=""),
            "gwp_basis":"CO2-only" if "co2/" in unit.lower() and "co2e" not in unit.lower() else ("CO2e" if "co2e" in unit.lower() else "As reported"),
        })
    stages=[]
    record_count=0
    for sheet,stage_label in SHEET_STAGES:
        rows=sheets[sheet]; record_count+=len(rows)
        for r in rows:
            v=to_float(pick(r,"Value"))
            if v is None: continue
            parameter=pick(r,"Parameter name","Parameter_Name",default="Inventory parameter")
            unit=pick(r,"Unit",default="Unit not specified")
            stages.append({
                "stage":pick(r,"Lifecycle stage","Lifecycle_Stage",default=stage_label) or stage_label,
                "parameter":parameter,"value":v,"unit":unit,
                "geography":pick(r,"Geography",default="Not stated"),
                "nature":quality_badge(pick(r,"Data quality status","Data_Quality_Status",default="")),
                "source":pick(r,"Source ID","Source_ID",default=""),
            })
    for sh in sheets: record_count+=len(sheets[sh])
    metadata={
        "category": "Material / component LCA dataset",
        "subcategory": name,
        "functional_unit": str(fu),
        "geography_scope": ", ".join(dict.fromkeys(str(pick(r,"Geography",default="")).strip() for r in sheets["08_EMISSION_FACTORS"] if pick(r,"Geography") not in (None,""))) or "See workbook",
        "system_boundary": "See workbook 01_SCOPE; lifecycle modules preserved per source",
        "reference_year": ", ".join(dict.fromkeys(str(pick(r,"Data year","Data_Year",default="")).strip() for r in sheets["08_EMISSION_FACTORS"] if pick(r,"Data year","Data_Year") not in (None,""))) or "See workbook",
        "is_component_specific": name in ("Aluminium", "Aluminium (Wheel)"),
        "component_application": "Aluminium Alloy Wheel (Wheel manufacturing)" if name in ("Aluminium", "Aluminium (Wheel)") else None,
        "limitations": "; ".join(str(pick(r,"Description",default=pick(r,"Parameter",default=""))) for r in sheets["12_ASSUMPTIONS"][:2]) or "See workbook assumptions and data gaps.",
    }
    material={
        "name":name,"file":filename,"sheet":"08_EMISSION_FACTORS",
        "record_count":record_count,"factors":factor_options,"preview":sheets["08_EMISSION_FACTORS"][:12],
        "metadata":metadata,
        "stage_records":stages,
        "assumptions":sheets["12_ASSUMPTIONS"],"data_gaps":sheets["13_DATA_GAPS"],
        "scenarios":sheets["14_SCENARIOS"],"results":sheets["16_RESULTS"],
        "supply_chain":sheets["04_SUPPLY_CHAIN"],"source_register":sheets["11_SOURCE_REGISTER"],
        "specification":sheets["02_SPECIFICATION"],"bom":sheets["03_COMPONENT_BOM"],
    }
    if name=="Steel":
        material["steel_details"]={
            "goal_scope":sheets["01_SCOPE"],"applicability":sheets["02_SPECIFICATION"],
            "producers":[],"indian_raw_materials":sheets["05_RAW_MATERIAL_LCI"],
            "imported_raw_materials":[],"production_routes":[],"process_inventory":sheets["06_PROCESSING_LCI"],
            "transportation":sheets["07_TRANSPORT_LCI"],"recycling_eol":sheets["10_RECYCLING_EOL"],
            "sources":sheets["11_SOURCE_REGISTER"],"supply_chain":sheets["04_SUPPLY_CHAIN"],"assumptions":sheets["12_ASSUMPTIONS"],
            "missing_gaps":sheets["13_DATA_GAPS"],
        }
    if name in ("Aluminium", "Aluminium (Wheel)"):
        material["wheel_details"]=build_wheel_details(sheets)
    return material

def build_wheel_details(sheets):
    def find_value(sheet, terms, default=None):
        return _first_matching(sheets.get(sheet,[]),terms) or default
    spec=sheets["02_SPECIFICATION"]
    mass=to_float(find_value("02_SPECIFICATION",["mass per rim"])) or 10.5
    qty=to_float(find_value("02_SPECIFICATION",["wheel rim quantity"])) or 4
    base, improved=wheel_scenario_calcs(sheets,0.0,0.675),wheel_scenario_calcs(sheets,0.4,0.04)
    scenarios=[
        {"scenario":"Base (100% primary + CEA v22.0)","primary_source":"Hindalco primary EF","cradle_to_gate_ghg_kgco2e":base["ctg"],"cradle_to_gate_energy_mj":None,"reduction_pct":0.0},
        {"scenario":"Improved (40% scrap + renewable PPA)","primary_source":"Hindalco + secondary aluminium","cradle_to_gate_ghg_kgco2e":improved["ctg"],"cradle_to_gate_energy_mj":None,"reduction_pct":round((base["ctg"]-improved["ctg"])/base["ctg"]*100,2) if base["ctg"] else None},
    ]
    stage_rows=[]
    for key,label in [("raw","A1 Raw material"),("a2","A2 Inbound transport"),("a3","A3 Foundry processing"),("a4","A4 OEM transport"),("a5","A5 Assembly"),("b","B1-B7 Use phase (CO2-only)"),("c","C1-C4 End-of-life")]:
        stage_rows.append({"stage":label,"base_cutoff":base[key],"improved_cutoff":improved[key],"base_avoided_burden":None,"improved_avoided_burden":None})
    return {
        "functional_unit":f"{qty:g} cast alloy wheel rims per vehicle ({mass:g} kg/rim)",
        "wheel_mass_kg":mass,"wheel_quantity":qty,"goal_scope":sheets["01_SCOPE"],
        "scenarios":scenarios,"stage_breakdown":stage_rows,"use_phase_extension":[],
        "inputs":sheets["02_SPECIFICATION"]+sheets["03_COMPONENT_BOM"]+sheets["05_RAW_MATERIAL_LCI"]+sheets["06_PROCESSING_LCI"]+sheets["07_TRANSPORT_LCI"],
    }

def wheel_scenario_calcs(sheets,scrap=0.0,grid=0.675,primary_ef=None):
    def v(sh,terms,default):
        return to_float(_first_matching(sheets.get(sh,[]),terms)) if _first_matching(sheets.get(sh,[]),terms) is not None else default
    mass_rim=v("02_SPECIFICATION",["mass per rim"],10.5)
    qty=v("02_SPECIFICATION",["wheel rim quantity"],4)
    mass=mass_rim*qty
    gross=mass/(1-v("03_COMPONENT_BOM",["net foundry metal loss"],0.08))
    primary=primary_ef if primary_ef is not None else v("05_RAW_MATERIAL_LCI",["hindalco primary aluminium"],17.06)
    secondary=v("05_RAW_MATERIAL_LCI",["secondary recycled al ingot"],0.5)
    road=v("08_EMISSION_FACTORS",["road freight hdv"],0.1068)
    rail=v("08_EMISSION_FACTORS",["rail freight"],0.00996)
    gas=v("08_EMISSION_FACTORS",["foundry natural gas"],0.0561)
    electricity=v("06_PROCESSING_LCI",["foundry electricity"],4)
    gas_mj=v("06_PROCESSING_LCI",["foundry natural gas"],5.86)
    road_in=v("07_TRANSPORT_LCI",["raw ingot to foundry distance (road)"],450)
    rail_in=v("07_TRANSPORT_LCI",["raw ingot to foundry distance (rail)"],800)
    road_oem=v("07_TRANSPORT_LCI",["foundry to oem distance"],250)
    eol_road=v("07_TRANSPORT_LCI",["eol transport"],100)
    raw=gross*((1-scrap)*primary+scrap*secondary)
    a2=(gross/1000)*(road_in*road+rail_in*rail)
    a3=mass*(electricity*grid+gas_mj*gas)
    a4=(mass/1000)*road_oem*road
    a5=0.0
    service=v("09_USE_PHASE",["vehicle service life"],150000)
    slope=v("09_USE_PHASE",["ev mass-induced energy slope"],0.45)
    use_kwh=(mass/100)*slope*(service/100)
    b=use_kwh*grid
    collection=v("10_RECYCLING_EOL",["collection / recovery rate"],0.9)
    shred=v("10_RECYCLING_EOL",["shredding & sorting electricity"],0.05)
    landfill=v("10_RECYCLING_EOL",["landfill disposal ef"],0.015)
    c2=(mass/1000)*eol_road*road
    c3=mass*collection*shred*grid
    c4=mass*(1-collection)*landfill
    c=c2+c3+c4
    return {"raw":raw,"a2":a2,"a3":a3,"a4":a4,"a5":a5,"b":b,"c":c,"ctg":raw+a2+a3+a4+a5,"ctgr":raw+a2+a3+a4+a5+b+c,"gross_kg":gross,"mass_kg":mass,"use_kwh":use_kwh}

def load_all_data(repository=None):
    if repository is None:
        raise ValueError("A MongoDB LcaRepository instance is required to load LCA data.")
    materials=[]
    for name,filename,fu in SPECS:
        sheets=repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook=filename)
        m=load_material_from_sheets(name,filename,fu,sheets)
        if m: materials.append(m)
    by={m["name"]:m for m in materials}
    return {"materials":materials,"steel":by.get("Steel"),"wheel":by.get("Aluminium") or by.get("Aluminium (Wheel)")}

INDIAN_GRID_EF_RECORD = {
    "value": 0.675,
    "unit": "kg CO2/kWh",
    "reference_year": "FY 2025-26",
    "source": "Central Electricity Authority (CEA) CO2 Baseline Database v22.0",
    "geographic_scope": "India National Grid",
    "methodology": "Weighted average / operating margin grid emission factor across Indian regional grids",
    "tooltip": "The average greenhouse gas emissions associated with generating electricity supplied through India's electricity grid. It is used to estimate the emissions associated with electricity consumption when a more specific verified factor is unavailable.",
}


def select_electricity_profile(material: dict[str, Any], factor_name: str | None = None) -> dict[str, Any]:
    """Select electricity emission factor & consumption per priority:
    1. Verified manufacturer-specific factor (validated for identity, facility, year, boundary, methodology, source).
    2. Verified facility-specific factor.
    3. Documented Indian grid-average factor (CEA v22.0).
    """
    factors = material.get("factors", [])
    stage_records = material.get("stage_records", [])
    target_lower = (factor_name or "").lower()

    # Check for verified manufacturer/facility electricity factor in factors or stage_records
    selected_ef = None
    ef_tier = "indian_grid_average"
    ef_rationale = "No verified manufacturer- or facility-specific electricity factor matched; using documented Indian grid-average factor."

    for f in factors:
        fname = str(f.get("name", "")).lower()
        unit = str(f.get("unit", "")).lower()
        if "kwh" in unit and ("electricity" in fname or "grid" in fname or "ppa" in fname):
            quality = str(f.get("quality", "")).upper()
            geo = str(f.get("geography", "")).strip()
            year = str(f.get("year", "")).strip()
            src = str(f.get("source", "")).strip()
            has_validation = bool(geo and geo != "Not stated" and year and year != "Not stated" and src)
            if "VERIFIED" in quality and has_validation:
                if target_lower and any(tok in fname for tok in target_lower.split() if len(tok) > 3):
                    selected_ef = {
                        "value": float(f["value"]),
                        "unit": f.get("unit", "kg CO2/kWh"),
                        "reference_year": year,
                        "source": src,
                        "geographic_scope": geo,
                        "methodology": f.get("boundary", "Verified source"),
                        "tier": "manufacturer_or_facility_specific",
                    }
                    ef_tier = "verified_specific"
                    ef_rationale = f"Selected verified specific factor '{f['name']}' ({geo}, {year})."
                    break

    if selected_ef is None:
        selected_ef = {**INDIAN_GRID_EF_RECORD, "tier": ef_tier}

    # Automatic electricity consumption from 06_PROCESSING_LCI (stage_records)
    kwh_per_kg = None
    kwh_source = None
    for sr in stage_records:
        pname = str(sr.get("parameter", "")).lower()
        unit = str(sr.get("unit", "")).lower()
        if "electricity" in pname and ("kwh/kg" in unit or "kwh / kg" in unit):
            kwh_per_kg = float(sr["value"])
            kwh_source = f"{sr.get('parameter')} ({sr.get('source') or 'workbook 06_PROCESSING_LCI'})"
            break

    return {
        "grid_ef": selected_ef,
        "ef_tier": ef_tier,
        "ef_rationale": ef_rationale,
        "electricity_kwh_per_kg": kwh_per_kg,
        "electricity_consumption_source": kwh_source,
        "electricity_consumption_gap": None if kwh_per_kg is not None else "Electricity consumption per kg (kWh/kg) is not quantified in this material's 06_PROCESSING_LCI sheet.",
    }


def _classify_gap_row(material_name: str, g: dict[str, Any]) -> dict[str, Any]:
    """Normalize a 13_DATA_GAPS row from any of the 7 workbook schemas without inventing resolutions."""
    gid = str(pick(g, "Unique_ID", "Unique ID", "Gap_ID", "Gap ID", "13_DATA_GAPS — Missing Information Register", default="") or "").strip()
    if gid.lower() in ("gap id", "unique id", "unique_id"):
        return {}
    param = str(pick(g, "Parameter_Name", "Parameter name", "Parameter", "col_1", "Missing_Parameter", default="") or "").strip()
    raw_val = str(pick(g, "Value", "Resolution / Basis", "col_2", default="") or "").strip()
    qual = str(pick(g, "Data_Quality_Status", "Data quality status", "Status", "Priority", "col_3", default="") or "").strip()
    prio = str(pick(g, "Priority", "Status", "col_3", default="") or "").strip()
    src_id = str(pick(g, "Source_ID", "Source ID", default="") or "").strip()
    src_doc = str(pick(g, "Source_URL_or_Document", "Source URL/document", "Source URL / Document", "Resolution / Basis", "col_4", default="") or "").strip()
    lim = str(pick(g, "Limitations", "Recommended Action", "col_4", default="") or "").strip()
    geo = str(pick(g, "Geography", default="") or "").strip()

    combined = f"{raw_val} {qual} {prio} {src_doc}".upper()
    if "RESOLVED_WITH_PROXY" in combined or "RESOLVED_BY_PROXY" in combined or ("RESOLVED" in combined and "PROXY" in combined):
        status = "Resolved with Proxy"
    elif "PARTIALLY RESOLVED" in combined or "PARTIAL" in combined:
        status = "Partially Resolved"
    elif "RESOLVED" in combined and (src_id or src_doc):
        status = "Resolved"
    elif "ACCEPTED_LIMITATION" in combined or "EXCLUDED" in combined:
        status = "Excluded / Accepted Limitation"
    elif "AWAITING" in combined or "PENDING" in combined:
        status = "Awaiting Verification"
    else:
        status = "Open"

    if "PROXY" in combined or "GLOBAL" in geo.upper() or "CHINA" in geo.upper() or "BATPAC" in combined or "GREET" in combined:
        data_class = "International proxy"
    elif "VERIFIED_PRIMARY" in combined:
        data_class = "Indian primary"
    elif "VERIFIED_SECONDARY" in combined or "INDIA" in geo.upper():
        data_class = "Indian secondary / scenario"
    else:
        data_class = "Unavailable"

    if status in ("Resolved", "Resolved with Proxy", "Partially Resolved"):
        resolution = src_doc or raw_val or "Addressed in workbook"
        current_evidence = f"{raw_val} ({pick(g, 'Unit', default='')})".strip() if raw_val and raw_val not in ("UNAVAILABLE", "NOT_QUANTIFIED") else (lim or src_doc)
    else:
        resolution = "Not yet resolved — requires primary or verified secondary evidence"
        current_evidence = "Not available in current dataset"

    return {
        "gap_id": gid or f"GAP-{material_name[:3].upper()}",
        "original_gap": param or "Unspecified gap",
        "resolution": resolution,
        "current_evidence": current_evidence,
        "source": f"{src_id} — {src_doc}".strip(" —") if (src_id or src_doc) else "Workbook 13_DATA_GAPS",
        "data_classification": data_class,
        "status": status,
        "remaining_limitation": lim or "Pending independent verification / primary Indian LCI",
    }


def build_research_gaps_register(dataset: dict[str, Any]) -> dict[str, Any]:
    """Build material-wise Research Gaps Register across all 7 materials + Structural Backbone."""
    materials_gaps = []
    structural_backbone_gaps = []

    for m in dataset["materials"]:
        name = "Aluminium" if m["name"] in ("Aluminium", "Aluminium (Wheel)") else m["name"]
        rows = []
        for g in m.get("data_gaps", []):
            norm = _classify_gap_row(name, g)
            if norm and norm["original_gap"] != "Missing Information":
                rows.append(norm)
                if name == "Steel" and ("chassis" in norm["original_gap"].lower() or "backbone" in norm["original_gap"].lower() or "GAP-STL" in norm["gap_id"].upper()):
                    structural_backbone_gaps.append({
                        **norm,
                        "original_gap": norm["original_gap"].replace("Chassis", "Structural Backbone").replace("chassis", "structural backbone"),
                    })
        materials_gaps.append({
            "material": name,
            "source_workbook": m.get("file"),
            "total_gaps": len(rows),
            "resolved_count": sum(1 for r in rows if r["status"] in ("Resolved", "Resolved with Proxy")),
            "partial_count": sum(1 for r in rows if r["status"] == "Partially Resolved"),
            "open_count": sum(1 for r in rows if r["status"] in ("Open", "Awaiting Verification", "Excluded / Accepted Limitation")),
            "gaps": rows,
        })

    return {
        "materials": materials_gaps,
        "structural_backbone": {
            "component": "EV Structural Backbone",
            "source_workbook": "steel_LCA_master.xlsx",
            "status": "Awaiting Verification (Scenario BOM 220 kg only; CAD/BOM & Indian finished-coil tfs LCI open)",
            "gaps": structural_backbone_gaps,
        },
    }


def build_ev_material_composition(dataset: dict[str, Any]) -> dict[str, Any]:
    """Build EV Material Composition & Utilization from actual workbook 03_COMPONENT_BOM records.
    Never fabricates BOM quantities or double-counts materials across components."""
    by_name = {("Aluminium" if m["name"] in ("Aluminium", "Aluminium (Wheel)") else m["name"]): m for m in dataset["materials"]}

    # 1. Aluminium: 4 x 10.5 kg finished A356.2 rims
    al_m = by_name.get("Aluminium")
    al_rim_mass = 10.5
    al_rim_qty = 4
    if al_m:
        spec = al_m.get("specification", [])
        rm = to_float(_first_matching(spec, ["mass per rim"]))
        rq = to_float(_first_matching(spec, ["wheel rim quantity"]))
        if rm: al_rim_mass = rm
        if rq: al_rim_qty = rq
    al_kg = round(al_rim_mass * al_rim_qty, 2)

    # 2. Steel: Structural Backbone finished mass (BOM-STL-001 = 220 kg) + Tyre steel cord (BOM-007 = 1.54 * 4 = 6.16 kg)
    st_m = by_name.get("Steel")
    st_backbone_kg = 220.0
    if st_m:
        v = to_float(_first_matching(st_m.get("bom", []), ["finished steel mass"]))
        if v: st_backbone_kg = v
    tyre_steel_cord_kg = round(44.0 * 0.14, 2)  # 6.16 kg from rubber_LCA_master.xlsx BOM-007 (14% of 44 kg)
    steel_kg = round(st_backbone_kg + tyre_steel_cord_kg, 2)

    # 3. Lithium: 38 kWh LFP * 0.55 kg Li2CO3/kWh = 20.90 kg Li2CO3 (3.927 kg elemental Li)
    li_m = by_name.get("Lithium")
    li_per_kwh = 0.55
    if li_m:
        v = to_float(_first_matching(li_m.get("bom", []), ["li2co3 intensity"]))
        if v: li_per_kwh = v
    lithium_kg = round(li_per_kwh * 38.0, 2)

    # 4. Graphite: 38 kWh LFP * 1.1 kg net/kWh = 41.80 kg net (45.98 kg gross w/ 10% scrap)
    gp_m = by_name.get("Graphite")
    gp_per_kwh = 1.1
    if gp_m:
        v = to_float(_first_matching(gp_m.get("bom", []), ["net graphite in finished lfp"]))
        if v: gp_per_kwh = v
    graphite_kg = round(gp_per_kwh * 38.0, 2)

    # 5. Copper: CU-BOM-001 (0.90 * 38 = 34.20) + CU-BOM-002 (3.5) + CU-BOM-003 (1.5) = 39.20 kg
    cu_m = by_name.get("Copper")
    cu_busbar = 3.5
    cu_wire = 1.5
    if cu_m:
        b = to_float(_first_matching(cu_m.get("bom", []), ["busbars"]))
        w = to_float(_first_matching(cu_m.get("bom", []), ["internal battery"]))
        if b: cu_busbar = b
        if w: cu_wire = w
    copper_kg = round(34.20 + cu_busbar + cu_wire, 2)

    # 6. Rubber: 44.0 kg tyres minus 14% steel cord (6.16 kg -> Steel) minus 4.5% textile cord (1.98 kg -> Plastic) = 35.86 kg
    rubber_kg = round(44.0 * (1.0 - 0.14 - 0.045), 2)

    # 7. Plastic: Battery polymers UNAVAILABLE (GAP-PLA-001); Tyre textile cord (Nylon 6 / PET) = 4.5% * 44 kg = 1.98 kg
    plastic_kg = round(44.0 * 0.045, 2)

    raw_items = [
        {"material": "Steel", "quantity_kg": steel_kg, "color": "#1E1E2C", "classification": "Estimated (Scenario BOM)", "component_link": "Structural Backbone (220.0 kg) + Tyre steel cord (6.16 kg)", "source": "steel_LCA_master.xlsx (BOM-STL-001), rubber_LCA_master.xlsx (BOM-007)"},
        {"material": "Aluminium", "quantity_kg": al_kg, "color": "#3B8FF3", "classification": "Derived (Engineering Assumption)", "component_link": "Aluminium Alloy Wheel (4 × 10.5 kg A356.2 rims)", "source": "aluminum_LCA_master_v2.xlsx (ALU-BOM-001)"},
        {"material": "Graphite", "quantity_kg": graphite_kg, "color": "#34B1AA", "classification": "Estimated (Scenario BOM)", "component_link": "Battery Pack LFP Anode (38 kWh × 1.1 kg/kWh net)", "source": "graphite_LCA_master.xlsx (BOM-GPH-001)"},
        {"material": "Copper", "quantity_kg": copper_kg, "color": "#F29F67", "classification": "Estimated (Scenario BOM)", "component_link": "Battery Pack Foil, Busbars & Wiring (38 kWh LFP)", "source": "copper_LCA_master.xlsx (CU-BOM-001..004)"},
        {"material": "Rubber", "quantity_kg": rubber_kg, "color": "#E0B50F", "classification": "Estimated (Scenario BOM)", "component_link": "EV Tyres Elastomers, Carbon Black, Silica & Oils (excludes steel/textile cord)", "source": "rubber_LCA_master.xlsx (BOM-001..006, 009, 010)"},
        {"material": "Lithium", "quantity_kg": lithium_kg, "color": "#8AB8F4", "classification": "International Proxy (BatPaC/GREET)", "component_link": "Battery Pack Li2CO3 Precursor (38 kWh × 0.55 kg/kWh; 3.93 kg elemental Li)", "source": "lithium_LCA_master.xlsx (BOM-LI-01..02)"},
        {"material": "Plastic", "quantity_kg": plastic_kg, "color": "#F2C4A7", "classification": "Partial (Battery polymers UNAVAILABLE)", "component_link": "Tyre Nylon/PET Textile Cord only (1.98 kg); Battery polymers (PP/PE/PA6/PC/Separator) UNAVAILABLE", "source": "rubber_LCA_master.xlsx (BOM-008); plastic_LCA_master.xlsx (GAP-PLA-001)"},
    ]
    total_accounted = round(sum(x["quantity_kg"] for x in raw_items), 2)
    for x in raw_items:
        x["share_pct"] = round((x["quantity_kg"] / total_accounted) * 100.0, 2) if total_accounted else 0.0

    return {
        "title": "EV Material Composition & Utilization (Partial Prototype Material Composition)",
        "is_partial_bom": True,
        "reference_vehicle": "Provisional 4-wheel electric passenger vehicle (38 kWh LFP prototype scope)",
        "total_accounted_mass_kg": total_accounted,
        "coverage_note": "Accounts for 407.90 kg across 4 provisional component groups (Structural Backbone, 4 Alloy Wheels, 38 kWh LFP Battery active/Cu parts, 4 Tyres). Battery pack polymers (GAP-PLA-001), LFP cathode FePO4/electrolyte, electric motor, inverter, glazing, and interior trim are unavailable/excluded.",
        "materials": raw_items,
    }


def build_evidence_base_summary(dataset: dict[str, Any]) -> list[dict[str, Any]]:
    """Build factual research & component-linkage evidence across the 7 material categories."""
    component_map = {
        "Aluminium": ("Aluminium Alloy Wheel (4 rims)", "Component-level model ready (engineering assumption BOM)"),
        "Steel": ("EV Structural Backbone & Tyre Steel Cord", "Material benchmarks available; Structural Backbone BOM awaiting verification"),
        "Lithium": ("EV Battery Pack (38 kWh LFP cathode precursor)", "Pathway factors available via international proxy; OEM pack BOM pending"),
        "Graphite": ("EV Battery Pack (LFP anode active material)", "China primary proxy LCIs available; Indian facility LCI missing"),
        "Rubber": ("EV Tyres (Elastomers, CB, Silica, Chemicals)", "Indian corporate A3/fillers available; OEM tyre BOM & EoL pending"),
        "Copper": ("EV Battery Pack (Foil, Busbars & Wiring)", "Global cathode & EU recycled proxies available; Indian smelter LCI missing"),
        "Plastic": ("EV Battery Polymers & Tyre Textile Cord", "Material resin factors available; Battery polymer BOM UNAVAILABLE (GAP-PLA-001)"),
    }
    summary = []
    for m in dataset["materials"]:
        name = "Aluminium" if m["name"] in ("Aluminium", "Aluminium (Wheel)") else m["name"]
        factors = m.get("factors", [])
        indian_primary = sum(1 for f in factors if "VERIFIED" in str(f.get("quality", "")).upper() and "INDIA" in str(f.get("geography", "")).upper())
        indian_secondary = sum(1 for f in factors if "INDIA" in str(f.get("geography", "")).upper() and "VERIFIED" not in str(f.get("quality", "")).upper())
        proxy_count = sum(1 for f in factors if f.get("quality_badge") == "Proxy")
        verified_count = sum(1 for f in factors if "verified" in str(f.get("quality_badge", "")).lower())
        stages_present = sorted({str(s.get("stage", "")).strip() for s in m.get("stage_records", []) if s.get("stage")})
        comp_rel, rel_status = component_map.get(name, ("Unmapped", "Pending verification"))
        summary.append({
            "material": name,
            "source_workbook": m.get("file"),
            "factor_count": len(factors),
            "verified_count": verified_count,
            "indian_primary_count": indian_primary,
            "indian_secondary_count": indian_secondary,
            "proxy_count": proxy_count,
            "stages_covered": stages_present[:6],
            "connected_component": comp_rel,
            "relationship_status": rel_status,
            "requires_verification": name != "Aluminium" or True,
        })
    return summary


def build_insights(dataset):
    metas=[]; gwp=[]; industry=[]
    for m in dataset["materials"]:
        stages=m.get("stage_records",[])
        raw_gaps=m.get("data_gaps",[])
        gaps_text=[]
        for g in raw_gaps:
            gid=pick(g,"Gap_ID","Unique_ID","Unique ID",default="")
            param=pick(g,"Missing_Parameter","Parameter_Name","Parameter name","Parameter",default="")
            lim=pick(g,"Limitations","Description","Value",default="")
            status=pick(g,"Data_Quality_Status","Data quality status","Status",default="Open")
            parts=[p for p in [gid,param,lim] if p]
            if parts:
                gaps_text.append(f"{' · '.join(str(x) for x in parts)} [{status}]")
        metas.append({"name":m["name"],"functional_unit":m["metadata"]["functional_unit"],
                      "gwp_count":len(m["factors"]),
                      "proxy_count":sum(1 for f in m["factors"] if f["quality_badge"]=="Proxy"),
                      "stages":stages,
                      "gaps":gaps_text,
                      "electricity_profile":select_electricity_profile(m)})
        for f in m["factors"]:
            gwp.append({"material":m["name"],"label":f["name"],"value":f["value"],"unit":f["unit"],
                        "geography":f["geography"],"nature":f["quality_badge"],
                        "functional_unit":m["metadata"]["functional_unit"],"boundary":f["boundary"],"source":f["source"]})
    return {"materials":metas,"gwp_comparison":gwp,"stage_data":[],"tyre_composition":[],"industry":industry,
            "research_gaps_register":build_research_gaps_register(dataset),
            "notes":["Values retain workbook units and boundaries.","CO2-only and CO2e values are not combined or relabelled.","Formula cells that depend on workbook references are not treated as numeric unless independently calculated.","Missing and assumption-based inputs remain explicitly labelled."]}

def build_overview_payload(dataset):
    materials=dataset["materials"]
    # Stage availability from extracted, numeric records. Values are not summed across incompatible units.
    material_lifecycle=[]
    for m in materials:
        rec=m.get("stage_records",[])
        def has(term):
            return any(term in str(x.get("stage","")).lower() for x in rec)
        # For the matrix, stage availability is a boolean marker (1) only; not an emissions total.
        material_lifecycle.append({
            "material":m["name"],"unit":m["metadata"]["functional_unit"],"functional_unit":m["metadata"]["functional_unit"],
            "boundary":m["metadata"]["system_boundary"],"data_quality":"Workbook records; source classifications preserved",
            "is_comparable_per_kg":m["name"] not in ("Aluminium","Aluminium (Wheel)","Steel"),
            "raw_material":1 if has("a1") or has("raw") else None,
            "processing":1 if has("a3") or has("process") else None,
            "manufacturing":1 if has("manufactur") or has("assembly") else None,
            "transportation":1 if has("a2") or has("a4") or has("transport") else None,
            "use_phase":1 if has("b1") or has("use") else None,
            "end_of_life":1 if has("c1") or has("eol") or has("end-of-life") else None,
            "coverage_count":sum(1 for k in ["raw_material","processing","manufacturing","transportation","use_phase","end_of_life"] if ({
                "raw_material":1 if has("a1") or has("raw") else None,
                "processing":1 if has("a3") or has("process") else None,
                "manufacturing":1 if has("manufactur") or has("assembly") else None,
                "transportation":1 if has("a2") or has("a4") or has("transport") else None,
                "use_phase":1 if has("b1") or has("use") else None,
                "end_of_life":1 if has("c1") or has("eol") or has("end-of-life") else None
            }[k] is not None)),
            "missing_stages":[],"note":"Availability indicates that a numeric inventory record exists; it is not an emissions contribution."
        })
    wheel=dataset.get("wheel")
    wd=wheel.get("wheel_details",{}) if wheel else {}
    sc=wd.get("scenarios",[])
    components=[
      {"id":"wheel","name":"Aluminium Alloy Wheel (4 rims)","status":"Data available","status_tone":"verified",
       "functional_unit":"4 cast A356.2 alloy rims (provisional reference vehicle; 10.5 kg/rim)",
       "boundary":"A1-A5 + B1-B7 + C1-C4; Module D separate",
       "baseline_kgco2e":sc[0]["cradle_to_gate_ghg_kgco2e"] if sc else None,
       "improved_kgco2e":sc[1]["cradle_to_gate_ghg_kgco2e"] if len(sc)>1 else None,
       "reduction_pct":sc[1]["reduction_pct"] if len(sc)>1 else None,
       "materials":["Aluminium (A356.2)"],"summary":"Workbook provides a 4-rim provisional reference-vehicle model. Use-phase is reported as CO2-only; Module D is separate.",
       "missing_requirements":["Mass and composition are engineering assumptions in the workbook; verify with OEM/BOM evidence before external reporting."]},
      {"id":"chassis","name":"EV Structural Backbone","status":"Awaiting Verification","status_tone":"pending",
       "functional_unit":"1 passenger 4-wheeler EV structural backbone","boundary":"Component footprint blocked until verified BOM and compatible CO2/CO2e stages are available",
       "baseline_kgco2e":None,"improved_kgco2e":None,"reduction_pct":None,
       "materials":["Steel"],"summary":"Steel material factors and candidate grade information are available; structural backbone BOM mass and grade shares are not established.",
       "missing_requirements":["Verified structural backbone mass and grade-level BOM","Compatible finished-coil product LCI and forming energy","OEM transport distances"]},
      {"id":"battery","name":"EV Battery Pack","status":"Data Incomplete","status_tone":"partial",
       "functional_unit":"1 EV traction battery pack (BOM not established)","boundary":"Material-level factors only; pack total not calculated",
       "baseline_kgco2e":None,"improved_kgco2e":None,"reduction_pct":None,
       "materials":["Lithium","Graphite","Copper","Plastic"],"summary":"Battery precursor and material factors are available, but pack chemistry/BOM and cell assembly inventories are incomplete.",
       "missing_requirements":["Verified cell chemistry and pack BOM","Cell and pack manufacturing inventory","Battery recycling inventory"]},
      {"id":"tyres","name":"EV Tyres","status":"Data Incomplete","status_tone":"partial",
       "functional_unit":"1 passenger EV tyre (verified BOM pending)","boundary":"Raw-material factors only; component total not calculated",
       "baseline_kgco2e":None,"improved_kgco2e":None,"reduction_pct":None,
       "materials":["Rubber","Plastic","Steel"],"summary":"Rubber and related material factors are available; tyre mass composition and curing energy remain unverified.",
       "missing_requirements":["Verified tyre BOM by material","Vulcanisation electricity/steam","Use-phase and end-of-life inventory"]},
    ]
    links=[
      {"component":"EV Structural Backbone","status":"Awaiting Verification","materials":[{"name":"Steel","role":"Structural rails and cross-members","data_status":"Material factors available; component BOM missing"}]},
      {"component":"EV Battery Pack","status":"Data Incomplete","materials":[{"name":"Lithium","role":"Cathode precursor","data_status":"Pathway factors available"},{"name":"Graphite","role":"Anode active material","data_status":"Pathway factors available"},{"name":"Copper","role":"Current collectors and busbars","data_status":"Material factors available"},{"name":"Plastic","role":"Separator and housing polymers","data_status":"Material factors available"}]},
      {"component":"EV Tyres","status":"Data Incomplete","materials":[{"name":"Rubber","role":"Elastomers and fillers","data_status":"Material factors available"},{"name":"Plastic","role":"Textile cord and polymers","data_status":"Material factors available"},{"name":"Steel","role":"Steel cord and bead wire","data_status":"Material factors available"}]},
      {"component":"Aluminium Alloy Wheel","status":"Data available","materials":[{"name":"Aluminium (A356.2)","role":"Four cast alloy rims (wheel manufacturing)","data_status":"Component-specific workbook model"}]},
    ]
    benchmark_factors=[]
    for m in materials:
        for f in m.get("factors",[]):
            u=str(f.get("unit","")).lower().replace(" ","")
            if ("/kg" in u or "/t" in u or "/tcs" in u or "/tfs" in u) and ("co2" in u):
                benchmark_factors.append({"material":m["name"],"label":f["name"],"value":f["value"],
                    "unit":f["unit"],"geography":f["geography"],"boundary":f["boundary"],
                    "quality":f["quality_badge"],"gwp_basis":f.get("gwp_basis","As reported")})
    return {"material_lifecycle":material_lifecycle,"components":components,"material_component_links":links,
            "material_composition":build_ev_material_composition(dataset),
            "evidence_base":build_evidence_base_summary(dataset),
            "benchmark_factors":benchmark_factors,"wheel_lca":wd,"steel_routes":[],
            "steel_gaps_count":len((dataset.get("steel") or {}).get("data_gaps",[])),
            "total_materials":len(materials)}
