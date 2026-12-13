from __future__ import annotations
from pathlib import Path
from typing import Any
import ast, operator, re, openpyxl

ROOT = Path(__file__).parent
DATA = ROOT / "data"

SPECS = [
    ("Steel", "steel_LCA_master.xlsx", "1 metric tonne crude steel (tcs) or finished coil (tfs) — separate bases"),
    ("Aluminium (Wheel)", "aluminum_LCA_master_v2.xlsx", "4 cast A356.2 alloy wheel rims per MG Windsor EV reference vehicle; 10.5 kg/rim"),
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

def read_sheet(path: Path, sheet: str) -> list[dict[str, Any]]:
    if not path.exists(): return []
    wb=openpyxl.load_workbook(path,data_only=False,read_only=True)
    if sheet not in wb.sheetnames: wb.close(); return []
    ws=wb[sheet]
    rows=list(ws.iter_rows(values_only=True)); wb.close()
    if not rows: return []
    header_idx=0
    for i,row in enumerate(rows[:6]):
        cells=[str(x).strip().lower() for x in row if x is not None]
        if any(x in {"unique id","unique_id","unique_id","parameter name","parameter_name","source id","scenario id","calc id","formula id"} for x in cells):
            header_idx=i; break
        if len(cells)>=3 and any("parameter" in x for x in cells):
            header_idx=i; break
    headers=[str(x).strip() if x is not None else f"Column {j+1}" for j,x in enumerate(rows[header_idx])]
    out=[]
    for row in rows[header_idx+1:]:
        if not any(x is not None for x in row): continue
        d={headers[i]:val(row[i]) for i in range(min(len(headers),len(row))) if headers[i]}
        if any(v is not None for v in d.values()): out.append(d)
    return out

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

def load_material(name, filename, fallback_fu):
    path=DATA/filename
    if not path.exists(): return None
    sheets={s:read_sheet(path,s) for s in [
        "01_SCOPE","02_SPECIFICATION","03_COMPONENT_BOM","04_SUPPLY_CHAIN",
        "05_RAW_MATERIAL_LCI","06_PROCESSING_LCI","07_TRANSPORT_LCI",
        "08_EMISSION_FACTORS","09_USE_PHASE","10_RECYCLING_EOL",
        "11_SOURCE_REGISTER","12_ASSUMPTIONS","13_DATA_GAPS",
        "14_SCENARIOS","15_CALCULATION_ENGINE","16_RESULTS"
    ]}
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
        "is_component_specific": name=="Aluminium (Wheel)",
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
    if name=="Aluminium (Wheel)":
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

def load_all_data():
    materials=[]
    for name,filename,fu in SPECS:
        m=load_material(name,filename,fu)
        if m: materials.append(m)
    by={m["name"]:m for m in materials}
    return {"materials":materials,"steel":by.get("Steel"),"wheel":by.get("Aluminium (Wheel)")}

def build_insights(dataset):
    metas=[]; gwp=[]; industry=[]
    for m in dataset["materials"]:
        stages=m.get("stage_records",[])
        metas.append({"name":m["name"],"functional_unit":m["metadata"]["functional_unit"],
                      "gwp_count":len(m["factors"]),
                      "proxy_count":sum(1 for f in m["factors"] if f["quality_badge"]=="Proxy"),
                      "stages":stages})
        for f in m["factors"]:
            gwp.append({"material":m["name"],"label":f["name"],"value":f["value"],"unit":f["unit"],
                        "geography":f["geography"],"nature":f["quality_badge"],
                        "functional_unit":m["metadata"]["functional_unit"],"boundary":f["boundary"],"source":f["source"]})
    return {"materials":metas,"gwp_comparison":gwp,"stage_data":[],"tyre_composition":[],"industry":industry,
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
            "is_comparable_per_kg":m["name"] not in ("Aluminium (Wheel)","Steel"),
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
      {"id":"wheel","name":"Aluminium Alloy Wheels (4 rims)","status":"Data available","status_tone":"verified",
       "functional_unit":"4 cast A356.2 alloy rims per MG Windsor EV reference vehicle (10.5 kg/rim)",
       "boundary":"A1-A5 + B1-B7 + C1-C4; Module D separate",
       "baseline_kgco2e":sc[0]["cradle_to_gate_ghg_kgco2e"] if sc else None,
       "improved_kgco2e":sc[1]["cradle_to_gate_ghg_kgco2e"] if len(sc)>1 else None,
       "reduction_pct":sc[1]["reduction_pct"] if len(sc)>1 else None,
       "materials":["Aluminium (A356.2)"],"summary":"Workbook provides a 4-rim reference-vehicle model. Use-phase is reported as CO2-only; Module D is separate.",
       "missing_requirements":["Mass and composition are engineering assumptions in the workbook; verify with OEM/BOM evidence before external reporting."]},
      {"id":"chassis","name":"EV Chassis / Structural Backbone","status":"BOM required","status_tone":"pending",
       "functional_unit":"1 passenger 4-wheeler EV chassis backbone","boundary":"Component footprint blocked until verified BOM and compatible CO2/CO2e stages are available",
       "baseline_kgco2e":None,"improved_kgco2e":None,"reduction_pct":None,
       "materials":["Steel"],"summary":"Steel material factors and candidate grade information are available; chassis BOM mass and grade shares are not established.",
       "missing_requirements":["Verified chassis mass and grade-level BOM","Compatible finished-coil product LCI and forming energy","OEM transport distances"]},
      {"id":"battery","name":"EV Battery Pack","status":"Partial assessment","status_tone":"partial",
       "functional_unit":"1 EV traction battery pack (BOM not established)","boundary":"Material-level factors only; pack total not calculated",
       "baseline_kgco2e":None,"improved_kgco2e":None,"reduction_pct":None,
       "materials":["Lithium","Graphite","Copper","Plastic"],"summary":"Battery precursor and material factors are available, but pack chemistry/BOM and cell assembly inventories are incomplete.",
       "missing_requirements":["Verified cell chemistry and pack BOM","Cell and pack manufacturing inventory","Battery recycling inventory"]},
      {"id":"tyres","name":"EV Tyres","status":"Partial assessment","status_tone":"partial",
       "functional_unit":"1 passenger EV tyre (verified BOM pending)","boundary":"Raw-material factors only; component total not calculated",
       "baseline_kgco2e":None,"improved_kgco2e":None,"reduction_pct":None,
       "materials":["Rubber","Plastic","Steel"],"summary":"Rubber and related material factors are available; tyre mass composition and curing energy remain unverified.",
       "missing_requirements":["Verified tyre BOM by material","Vulcanisation electricity/steam","Use-phase and end-of-life inventory"]},
    ]
    links=[
      {"component":"EV Chassis / Backbone","status":"BOM required","materials":[{"name":"Steel","role":"Structural rails and cross-members","data_status":"Material factors available; component BOM missing"}]},
      {"component":"EV Battery Pack","status":"Partial assessment","materials":[{"name":"Lithium","role":"Cathode precursor","data_status":"Pathway factors available"},{"name":"Graphite","role":"Anode active material","data_status":"Pathway factors available"},{"name":"Copper","role":"Current collectors and busbars","data_status":"Material factors available"},{"name":"Plastic","role":"Separator and housing polymers","data_status":"Material factors available"}]},
      {"component":"EV Tyres","status":"Partial assessment","materials":[{"name":"Rubber","role":"Elastomers and fillers","data_status":"Material factors available"},{"name":"Plastic","role":"Textile cord and polymers","data_status":"Material factors available"},{"name":"Steel","role":"Steel cord and bead wire","data_status":"Material factors available"}]},
      {"component":"Aluminium Alloy Wheels","status":"Data available","materials":[{"name":"Aluminium (A356.2)","role":"Four cast alloy rims per reference vehicle","data_status":"Component-specific workbook model"}]},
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
            "benchmark_factors":benchmark_factors,"wheel_lca":wd,"steel_routes":[],
            "steel_gaps_count":len((dataset.get("steel") or {}).get("data_gaps",[])),
            "total_materials":len(materials)}
