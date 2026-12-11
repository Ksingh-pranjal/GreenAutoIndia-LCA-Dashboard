from __future__ import annotations

from pathlib import Path
from typing import Any
import openpyxl

ROOT = Path(__file__).parent
DATA = ROOT / 'data'

LEGACY_FILES = {
    'Copper': ('copper_LCA_master.xlsx', 'Emission_Factors'),
    'Graphite': ('graphite_LCA_master.xlsx', 'Environmental Impact'),
    'Lithium': ('Lithium_Material_LCI_Register.xlsx', 'Environmental Impacts'),
    'Plastic': ('plastic_LCA_master.xlsx', 'LCI_Dataset'),
    'Rubber': ('rubber_LCA_master.xlsx', '16_Emission_Factors'),
}


def val(x: Any) -> Any:
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return x
    return str(x).strip()


def to_float(x: Any) -> float | None:
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return float(x)
    if isinstance(x, str):
        s = x.strip().replace(',', '')
        try:
            return float(s)
        except ValueError:
            return None
    return None


def rows_from_sheet(path: Path, sheet: str, max_header_scan: int = 8) -> list[dict[str, Any]]:
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    if sheet not in wb.sheetnames:
        wb.close()
        return []
    ws = wb[sheet]
    data = list(ws.iter_rows(values_only=True))
    wb.close()
    if not data:
        return []
    header_idx = 0
    for i, r in enumerate(data[:max_header_scan]):
        if sum(x is not None for x in r) >= 3:
            header_idx = i
            break
    headers = [
        str(x).strip() if x is not None else f'Column {j + 1}'
        for j, x in enumerate(data[header_idx])
    ]
    out: list[dict[str, Any]] = []
    for r in data[header_idx + 1 :]:
        if not any(x is not None for x in r):
            continue
        out.append({headers[i]: val(r[i]) for i in range(min(len(headers), len(r))) if headers[i]})
    return out


def _quality_badge(raw: str | None) -> str:
    s = (raw or '').upper()
    if 'VERIFIED_OPENED' in s or 'INDIA (OEM VERIFIED)' in s or 'INDIAN_PRIMARY' in s:
        return 'Source verified'
    if 'PROXY' in s:
        return 'Proxy'
    if 'DERIVED' in s or 'CALCULATED' in s:
        return 'Workbook-derived'
    if 'ASSUMPTION' in s or 'SCENARIO' in s or 'ESTIMATE' in s:
        return 'Estimated'
    if 'PARTIAL' in s:
        return 'Partial'
    if 'MISSING' in s:
        return 'Missing'
    return 'Workbook-derived'


def _load_legacy_material(material: str, filename: str, sheet: str) -> dict[str, Any] | None:
    path = DATA / filename
    if not path.exists():
        return None
    records = rows_from_sheet(path, sheet)
    factor_options: list[dict[str, Any]] = []

    if material == 'Copper':
        for r in records:
            unit = str(r.get('Unit', ''))
            v = r.get('Value')
            if isinstance(v, (int, float)) and ('kg CO2' in unit or 'tCO2' in unit):
                factor_options.append({
                    'name': r.get('Activity_or_Product', 'Emission factor'),
                    'value': float(v),
                    'unit': unit,
                    'geography': r.get('Geography', ''),
                    'year': r.get('Reference_Year', ''),
                    'quality': r.get('Data_Quality_Classification', ''),
                    'quality_badge': _quality_badge(r.get('Data_Quality_Classification')),
                    'boundary': r.get('System_Boundary', ''),
                    'source': r.get('Source_Document', filename),
                    'stage': 'Raw material / Processing' if 'Cu' in unit or 'cathode' in unit or 'rod' in unit or 'conc' in unit or 'ore' in unit else 'Auxiliary (Grid/Transport)',
                })
    elif material == 'Graphite':
        for r in records:
            v = r.get('GWP100 (kg CO2e/kg)')
            if isinstance(v, (int, float)):
                factor_options.append({
                    'name': r.get('Pathway', 'Graphite pathway'),
                    'value': float(v),
                    'unit': 'kg CO2e/kg',
                    'geography': 'See source register',
                    'year': 'Dataset reference',
                    'quality': 'Pathway-specific',
                    'quality_badge': 'Workbook-derived',
                    'boundary': r.get('Functional Unit', ''),
                    'source': filename,
                    'stage': 'Raw material & Processing (BAM)',
                })
    elif material == 'Lithium':
        for r in records:
            if 'Global Warming' in str(r.get('Impact Category', '')):
                v = r.get('Normalized Value (Low/Point)')
                if not isinstance(v, (int, float)):
                    v = r.get('Original Value (Low/Point)')
                if isinstance(v, (int, float)):
                    factor_options.append({
                        'name': r.get('Product & Pathway', 'Lithium pathway'),
                        'value': float(v),
                        'unit': 'kg CO2e/kg (numerically equivalent t/t)',
                        'geography': 'See source register',
                        'year': 'See source register',
                        'quality': 'Source-reported range point/low',
                        'quality_badge': 'Workbook-derived',
                        'boundary': r.get('System Boundary', ''),
                        'source': filename,
                        'stage': 'Raw material & Refining',
                    })
    elif material == 'Plastic':
        for r in records:
            v = r.get('GWP')
            if isinstance(v, (int, float)):
                factor_options.append({
                    'name': f"{r.get('Polymer_Name', 'Polymer')} — {r.get('Country', '')}",
                    'value': float(v),
                    'unit': 'kg CO2e/kg (dataset unit as reported)',
                    'geography': r.get('Country', ''),
                    'year': 'See source register',
                    'quality': 'Dataset-specific',
                    'quality_badge': 'Proxy' if 'Global' in str(r.get('Country', '')) or 'Proxy' in str(r.get('Country', '')) else 'Workbook-derived',
                    'boundary': r.get('Functional_Unit', ''),
                    'source': filename,
                    'stage': 'Raw material (Resin)',
                })
    elif material == 'Rubber':
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        if '25_LCA_Calculation_Engine' in wb.sheetnames:
            ws = wb['25_LCA_Calculation_Engine']
            rr = list(ws.iter_rows(values_only=True))
            headers = [str(x) if x is not None else '' for x in rr[0]]
            for row in rr[1:]:
                d = {headers[i]: row[i] for i in range(min(len(headers), len(row)))}
                for key, label in [
                    ('EF_A: Domestic-Max (kg CO2e/kg)', 'Domestic-max'),
                    ('EF_B: India Hybrid Mix (kg CO2e/kg)', 'India hybrid'),
                    ('EF_C: Import/High-LUC (kg CO2e/kg)', 'Import/high-LUC'),
                    ('EF_D: Low-Carbon/EAF (kg CO2e/kg)', 'Low-carbon/EAF'),
                ]:
                    v = d.get(key)
                    if isinstance(v, (int, float)):
                        factor_options.append({
                            'name': f"{d.get('Lifecycle Stage / Material', 'Rubber')} — {label}",
                            'value': float(v),
                            'unit': 'kg CO2e/kg',
                            'geography': 'Scenario-specific',
                            'year': 'See source register',
                            'quality': 'Scenario / mixed source quality',
                            'quality_badge': 'Estimated',
                            'boundary': 'Raw material stage',
                            'source': filename,
                            'stage': 'Raw material',
                        })
        wb.close()

    meta_map = {
        'Copper': {
            'category': 'Non-Ferrous Metal',
            'subcategory': 'Conductor / Cathode / Wire Rod',
            'functional_unit': '1 kg Cu / concentrate / rod (varies by factor)',
            'geography_scope': 'India (HCL) & Global/EU benchmarks',
            'system_boundary': 'Mining/Concentrate to Refined Cathode / Rod (varies by factor)',
            'reference_year': 'FY 2023-26',
            'is_component_specific': False,
            'limitations': 'Secondary Indian copper cathode EF is missing in workbook; HCL Scope 1+2 covers mining/beneficiation only.',
        },
        'Graphite': {
            'category': 'Battery Anode Material',
            'subcategory': 'Natural & Synthetic Graphite BAM',
            'functional_unit': '1 kg Battery Anode Material (BAM)',
            'geography_scope': 'Global / China / Quebec / US GREET proxies',
            'system_boundary': 'Cradle-to-gate (1 kg BAM)',
            'reference_year': '2023',
            'is_component_specific': False,
            'limitations': 'India-specific primary BAM LCI is unavailable; regional proxies used.',
        },
        'Lithium': {
            'category': 'Battery Cathode Precursor',
            'subcategory': 'Li2CO3 / LiOH·H2O',
            'functional_unit': '1 kg lithium compound (numerically equal to t/t)',
            'geography_scope': 'Chile (Brine), Australia->China (Spodumene)',
            'system_boundary': 'Cradle-to-delivery-gate (mine/well to port)',
            'reference_year': '2023-2024',
            'is_component_specific': False,
            'limitations': 'No domestic Indian lithium refining LCI; cell/pack assembly not included.',
        },
        'Plastic': {
            'category': 'Polymers',
            'subcategory': 'Polyolefins, Engineering Plastics',
            'functional_unit': '1 kg polymer resin at factory gate',
            'geography_scope': 'India (OPaL) & Global/Regional proxies',
            'system_boundary': 'Cradle-to-gate resin production',
            'reference_year': 'Dataset reference',
            'is_component_specific': False,
            'limitations': 'Component-level moulding energy and part BOMs are not included.',
        },
        'Rubber': {
            'category': 'Elastomers & Tyre Inputs',
            'subcategory': 'NR, SBR, PBR, Carbon Black, Silica, Cord',
            'functional_unit': '1 kg material input (tyre BOM mass not locked)',
            'geography_scope': 'India / Import hybrid scenarios',
            'system_boundary': 'Raw material stage (A1) per kg input',
            'reference_year': 'Scenario-based',
            'is_component_specific': False,
            'limitations': 'Tyre mass per component and vulcanisation energy are unpopulated in calculation engine.',
        },
    }

    return {
        'name': material,
        'file': filename,
        'sheet': sheet,
        'record_count': len(records),
        'factors': factor_options[:100],
        'preview': records[:12],
        'metadata': meta_map[material],
    }


def _load_steel_material() -> dict[str, Any] | None:
    path = DATA / 'steel_LCA_master.xlsx'
    if not path.exists():
        return None

    goal_scope = rows_from_sheet(path, 'README_Goal_Scope')
    applicability = rows_from_sheet(path, '1_Steel_Applicability')
    producers = rows_from_sheet(path, '2_Producers_Facilities')
    indian_raw = rows_from_sheet(path, '3_Indian_Raw_Materials')
    imported_raw = rows_from_sheet(path, '4_Imported_Raw_Materials')
    routes = rows_from_sheet(path, '5_Production_Routes')
    process_inv = rows_from_sheet(path, '6_Process_Stage_Inventory')
    ef_rows = rows_from_sheet(path, '8_Emission_Factors')
    transport = rows_from_sheet(path, '9_Transportation')
    eol_rows = rows_from_sheet(path, '10_Recycling_EoL')
    sources = rows_from_sheet(path, '11_Source_Register')
    assumptions = rows_from_sheet(path, '12_Assumptions_Limitations')
    missing_gaps = rows_from_sheet(path, '13_Missing_Data_Gaps')

    factor_options: list[dict[str, Any]] = []
    for r in ef_rows:
        v = to_float(r.get('Value'))
        if v is None:
            continue
        pg = str(r.get('Pathway_Group', ''))
        unit = str(r.get('Unit', ''))
        data_nature = str(r.get('Data_Nature', ''))
        ver_status = str(r.get('Verification_Status', ''))
        badge = _quality_badge(f'{ver_status} {data_nature}')
        if 'PROXY' in data_nature.upper():
            badge = 'Proxy'
        elif 'CORPORATE' in str(r.get('System_Boundary', '')).upper():
            badge = 'Source verified (Scope 1+2 only)'

        factor_options.append({
            'ef_id': r.get('EF_ID', ''),
            'name': f"{r.get('Process_Represented', 'Steel factor')} [{pg}]",
            'pathway_group': pg,
            'value': v,
            'unit': unit,
            'geography': r.get('Geography', 'India'),
            'year': r.get('Reporting_Year', ''),
            'quality': f"{ver_status} · {data_nature}",
            'quality_badge': badge,
            'boundary': r.get('System_Boundary', ''),
            'upstream_included': r.get('Upstream_Energy_Included', ''),
            'gwp_basis': r.get('GWP_Basis', ''),
            'source_id': r.get('Source_ID', ''),
            'source': f"steel_LCA_master.xlsx ({r.get('Source_ID', '')}, {r.get('Exact_Location', '')})",
            'limitations': r.get('Limitations', ''),
            'stage': 'Finished Coil (A1-A3)' if 'Finished' in pg else ('Crude Steel (tcs)' if 'Crude' in pg else 'Auxiliary'),
        })

    return {
        'name': 'Steel',
        'file': 'steel_LCA_master.xlsx',
        'sheet': '8_Emission_Factors',
        'record_count': len(ef_rows) + len(applicability) + len(producers) + len(routes) + len(eol_rows),
        'factors': factor_options,
        'preview': ef_rows[:12],
        'metadata': {
            'category': 'Ferrous Structural Metal',
            'subcategory': 'Carbon, HSLA & AHSS Candidate Grades (4W EV Chassis)',
            'functional_unit': '1 t crude steel (tcs) OR 1 t finished coil (tfs) — kept strictly separate',
            'geography_scope': 'India (MoS/GSI FY24, Corporate BRSR) + Worldsteel Asia Proxy (HRC/CRC/HDG)',
            'system_boundary': 'Crude steel gate / Corporate Scope 1+2 / Finished coil Cradle-to-Gate (A1-A3)',
            'reference_year': 'FY2023-24 to FY2025-26',
            'is_component_specific': False,
            'limitations': '4W EV chassis BOM mass, grade-wise shares, stamping energy, and OEM transport distances are missing; crude steel (tcs) cannot be equated 1:1 to finished automotive coil (tfs).',
        },
        'steel_details': {
            'goal_scope': goal_scope,
            'applicability': applicability,
            'producers': producers,
            'indian_raw_materials': indian_raw,
            'imported_raw_materials': imported_raw,
            'production_routes': routes,
            'process_inventory': process_inv,
            'transportation': transport,
            'recycling_eol': eol_rows,
            'sources': sources,
            'assumptions': assumptions,
            'missing_gaps': missing_gaps,
        },
    }


def _load_wheel_data() -> dict[str, Any] | None:
    path = DATA / 'wheel_LCA_master_v2.xlsx'
    if not path.exists():
        return None

    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)

    # Goal_Scope
    ws_gs = wb['Goal_Scope']
    goal_scope = []
    for i, r in enumerate(ws_gs.iter_rows(values_only=True)):
        if i >= 4 and len(r) >= 2 and r[0] is not None:
            goal_scope.append({'field': val(r[0]), 'value': val(r[1]), 'notes': val(r[2]) if len(r) > 2 else None})

    # Inputs
    inputs = rows_from_sheet(path, 'Inputs', max_header_scan=6)

    # EF_Database
    ef_db = rows_from_sheet(path, 'EF_Database', max_header_scan=6)

    # Results
    ws_res = wb['Results']
    res_rows = list(ws_res.iter_rows(values_only=True))
    scenarios = []
    for r in res_rows[5:10]:
        if len(r) >= 6 and r[0] is not None:
            scenarios.append({
                'scenario': val(r[0]),
                'primary_source': val(r[1]),
                'electricity_source': val(r[2]),
                'cradle_to_gate_ghg_kgco2e': to_float(r[3]),
                'cradle_to_gate_energy_mj': to_float(r[4]),
                'reduction_pct': round((to_float(r[5]) or 0.0) * 100.0, 4),
            })

    stage_breakdown = []
    for r in res_rows[13:19]:
        if len(r) >= 5 and r[0] is not None:
            stage_breakdown.append({
                'stage': val(r[0]),
                'base_cutoff': to_float(r[1]),
                'improved_cutoff': to_float(r[2]),
                'base_avoided_burden': to_float(r[3]),
                'improved_avoided_burden': to_float(r[4]),
            })

    use_phase_extension = []
    for r in res_rows[22:24]:
        if len(r) >= 6 and r[0] is not None:
            use_phase_extension.append({
                'case': val(r[0]),
                'fuel_slope_l_per_100km_100kg': to_float(r[1]),
                'service_life_km': to_float(r[2]),
                'fuel_ef': val(r[3]),
                'lifetime_fuel_ghg_kgco2e': to_float(r[4]),
                'status': val(r[5]),
            })

    # Interpretation
    ws_int = wb['Interpretation']
    int_rows = list(ws_int.iter_rows(values_only=True))
    interpretation = []
    for r in int_rows[5:10]:
        if len(r) >= 6 and r[0] is not None:
            interpretation.append({
                'stage': val(r[0]),
                'base_kgco2e': to_float(r[1]),
                'base_share_pct': round((to_float(r[2]) or 0.0) * 100.0, 2) if to_float(r[2]) is not None else None,
                'improved_kgco2e': to_float(r[3]),
                'improved_share_pct': round((to_float(r[4]) or 0.0) * 100.0, 2) if to_float(r[4]) is not None else None,
                'hotspot_class': val(r[5]),
            })

    wb.close()

    factor_options = []
    for r in ef_db:
        v = to_float(r.get('GHG_kgCO2e_per_unit'))
        if v is None:
            continue
        factor_options.append({
            'name': f"{r.get('Process', 'Process')} [{r.get('Category', '')}]",
            'value': v,
            'unit': f"kg CO2e/{r.get('Unit', 'unit')}",
            'geography': r.get('INDIA/PROXY', 'INDIA'),
            'year': r.get('Year', ''),
            'quality': r.get('INDIA/PROXY', ''),
            'quality_badge': _quality_badge(str(r.get('INDIA/PROXY', ''))),
            'boundary': f"Wheel LCA ({r.get('Category', '')})",
            'source': f"wheel_LCA_master_v2.xlsx — {r.get('Source', '')}",
            'stage': r.get('Category', ''),
            'energy_mj_per_unit': to_float(r.get('Energy_MJ_per_unit')),
            'notes': r.get('Technical Notes', ''),
        })

    return {
        'name': 'Aluminium (Wheel)',
        'file': 'wheel_LCA_master_v2.xlsx',
        'sheet': 'Results',
        'record_count': len(ef_db) + len(inputs) + len(scenarios) + len(stage_breakdown),
        'factors': factor_options,
        'preview': ef_db[:12],
        'metadata': {
            'category': 'Component-Specific LCA (Cast Aluminium Alloy Wheel)',
            'subcategory': '15x6J Cast A356.2 Alloy Wheel (Not generic vehicle aluminium)',
            'functional_unit': '1 cast aluminium alloy wheel (10.5 kg finished mass, 150,000 km service life)',
            'geography_scope': 'India (NITI Aayog, Vedanta SDR, CEA v20, SSWL Mehsana)',
            'system_boundary': 'Headline Cradle-to-Gate (Stages 1–3) + Separate Stage 5 EoL (Cut-off & Avoided Burden); Stage 4 Use Phase is illustrative only',
            'reference_year': '2021–2026',
            'is_component_specific': True,
            'limitations': 'Foundry electricity (4.0 kWh/kg) uses European RONAL proxy; Use Phase fuel-mass slope is illustrative/unvalidated and excluded from headline totals.',
        },
        'wheel_details': {
            'functional_unit': '1 cast aluminium alloy wheel (10.5 kg finished mass)',
            'wheel_mass_kg': 10.5,
            'net_foundry_loss': 0.08,
            'ingot_required_kg': 11.34,
            'goal_scope': goal_scope,
            'scenarios': scenarios,
            'stage_breakdown': stage_breakdown,
            'use_phase_extension': use_phase_extension,
            'interpretation': interpretation,
            'inputs': inputs,
            'ef_database': ef_db,
        },
    }


def load_all_data() -> dict[str, Any]:
    materials: list[dict[str, Any]] = []
    for name, (filename, sheet) in LEGACY_FILES.items():
        m = _load_legacy_material(name, filename, sheet)
        if m:
            materials.append(m)

    steel = _load_steel_material()
    if steel:
        materials.append(steel)

    wheel = _load_wheel_data()
    if wheel:
        materials.append(wheel)

    return {
        'materials': materials,
        'steel': steel,
        'wheel': wheel,
    }


def build_overview_payload(dataset: dict[str, Any]) -> dict[str, Any]:
    materials = dataset['materials']
    wheel = dataset.get('wheel')
    steel = dataset.get('steel')

    # Material-wise lifecycle coverage & representative verified values (never mixing incompatible units silently)
    material_lifecycle = [
        {
            'material': 'Steel',
            'unit': 'kg CO2/kg crude steel (tcs) | kg CO2e/kg finished coil (tfs)',
            'functional_unit': '1 kg crude steel (tcs) / 1 kg finished coil (tfs)',
            'boundary': 'Crude Steel Gate & Asia Finished Coil A1-A3',
            'data_quality': 'Source verified (India crude) / Proxy (Asia coil)',
            'is_comparable_per_kg': True,
            'raw_material': 2.54,  # Indian Steel National Avg 2.54 tCO2/tcs (= kg/kg)
            'processing': 2.34,    # Worldsteel Asia HRC Cradle-to-Gate 2.34 tCO2e/t
            'manufacturing': None, # Stamping energy missing (GAP-STL-002)
            'transportation': None,# Plant-to-OEM distances missing (GAP-STL-004)
            'use_phase': None,
            'end_of_life': -1.52,  # Worldsteel Asia Module D HRC credit (-1.52 tCO2e/t)
            'coverage_count': 3,
            'missing_stages': ['Manufacturing (stamping)', 'Transportation (A4)', 'Use phase'],
            'note': 'National crude avg 2.54 tCO2/tcs (FY24) & Asia HRC A1-A3 proxy 2.34 tCO2e/t. Crude steel != finished coil.',
        },
        {
            'material': 'Aluminium (Wheel)',
            'unit': 'kg CO2e / 10.5 kg wheel',
            'functional_unit': '1 cast aluminium alloy wheel (10.5 kg)',
            'boundary': 'Cradle-to-Gate (Stages 1-3) + Stage 5 EoL (Cut-off)',
            'data_quality': 'Workbook-derived (Component-specific)',
            'is_comparable_per_kg': False,
            'raw_material': 232.47,
            'processing': None,
            'manufacturing': 33.985833,
            'transportation': 0.91570752,
            'use_phase': None,     # Illustrative only (71.56), excluded from headline
            'end_of_life': 0.3592575,
            'coverage_count': 4,
            'missing_stages': ['Use phase (illustrative only, unvalidated)'],
            'note': 'Component-specific (1 wheel = 10.5 kg). Not comparable 1:1 with per-kg material intensities.',
        },
        {
            'material': 'Copper',
            'unit': 'kg CO2e / kg cathode',
            'functional_unit': '1 kg refined copper cathode',
            'boundary': 'Mining to Refined Cathode (Global) / HCL Mining Scope 1+2',
            'data_quality': 'Source verified / Global proxy',
            'is_comparable_per_kg': True,
            'raw_material': 3.63801,
            'processing': 1.907,   # EU Wire Rod 37% recycled
            'manufacturing': None,
            'transportation': None,
            'use_phase': None,
            'end_of_life': None,   # Secondary Copper Cathode India is None
            'coverage_count': 2,
            'missing_stages': ['Manufacturing', 'Transportation', 'Use phase', 'End-of-life (India secondary missing)'],
            'note': 'Global refined cathode 3.638 kg CO2e/kg; EU wire rod 1.907 kg CO2e/kg. Indian secondary cathode EF missing.',
        },
        {
            'material': 'Graphite',
            'unit': 'kg CO2e / kg BAM',
            'functional_unit': '1 kg Battery Anode Material (BAM)',
            'boundary': 'Cradle-to-Gate (1 kg BAM)',
            'data_quality': 'Proxy (China/GREET/Quebec)',
            'is_comparable_per_kg': True,
            'raw_material': 6.39,  # Natural Graphite BAM GREET 2023 (China Industrial: 9.616)
            'processing': None,
            'manufacturing': None,
            'transportation': None,
            'use_phase': None,
            'end_of_life': None,
            'coverage_count': 1,
            'missing_stages': ['Manufacturing (cell/pack)', 'Transportation', 'Use phase', 'End-of-life'],
            'note': 'GREET 2023 Natural Graphite BAM 6.39 kg CO2e/kg (China Industrial 9.616). India primary BAM unavailable.',
        },
        {
            'material': 'Lithium',
            'unit': 'kg CO2e / kg compound',
            'functional_unit': '1 kg Li2CO3 / LiOH·H2O',
            'boundary': 'Cradle-to-delivery-gate (mine/well to port)',
            'data_quality': 'Workbook-derived (Chile/AU-CN)',
            'is_comparable_per_kg': True,
            'raw_material': 2.7,   # Li2CO3 Brine Chile 2.7 (Spodumene AU->CN 20.4)
            'processing': None,
            'manufacturing': None,
            'transportation': None,
            'use_phase': None,
            'end_of_life': None,
            'coverage_count': 1,
            'missing_stages': ['Cell manufacturing', 'Transportation (to India)', 'Use phase', 'End-of-life'],
            'note': 'Brine Li2CO3 (Chile) 2.7 kg CO2e/kg; Spodumene (AU->CN) 20.4 kg CO2e/kg.',
        },
        {
            'material': 'Rubber',
            'unit': 'kg CO2e / kg input',
            'functional_unit': '1 kg elastomer/rubber input',
            'boundary': 'Raw material stage (A1)',
            'data_quality': 'Estimated (Scenario mix)',
            'is_comparable_per_kg': True,
            'raw_material': 3.05,  # Natural Rubber India Hybrid Mix 3.05
            'processing': None,
            'manufacturing': None,
            'transportation': None,
            'use_phase': None,
            'end_of_life': None,
            'coverage_count': 1,
            'missing_stages': ['Manufacturing (vulcanisation)', 'Transportation', 'Use phase', 'End-of-life'],
            'note': 'Natural Rubber India Hybrid Mix 3.05 kg CO2e/kg (Domestic-max 0.45; Import 7.30). Tyre BOM missing.',
        },
        {
            'material': 'Plastic',
            'unit': 'kg CO2e / kg polymer',
            'functional_unit': '1 kg polymer resin at factory gate',
            'boundary': 'Cradle-to-Gate resin production',
            'data_quality': 'Source verified (India OPaL) / Proxy',
            'is_comparable_per_kg': True,
            'raw_material': 1.097, # Mixed Polyolefins India (OPaL) 1.097
            'processing': None,
            'manufacturing': None,
            'transportation': None,
            'use_phase': None,
            'end_of_life': None,
            'coverage_count': 1,
            'missing_stages': ['Moulding / Manufacturing', 'Transportation', 'Use phase', 'End-of-life'],
            'note': 'India Mixed Polyolefins 1.097 kg CO2e/kg; PP Global proxy 1.25 kg CO2e/kg.',
        },
    ]

    wheel_details = wheel['wheel_details'] if wheel else {}
    steel_details = steel['steel_details'] if steel else {}

    components = [
        {
            'id': 'wheel',
            'name': 'Aluminium Alloy Wheel',
            'status': 'Data available',
            'status_tone': 'verified',
            'functional_unit': '1 cast aluminium alloy wheel (10.5 kg)',
            'boundary': 'Cradle-to-Gate (Stages 1–3) + Separate Stage 5 EoL',
            'baseline_kgco2e': 267.3715405,
            'improved_kgco2e': 124.0515805,
            'reduction_pct': 53.60,
            'materials': ['Aluminium (A356.2)'],
            'summary': 'Complete component LCA with 5 scenarios, Cut-off vs Avoided-Burden EoL, and 15 traceable LCI inputs.',
            'missing_requirements': ['Foundry electricity uses European proxy (4.0 kWh/kg); Use-phase fuel slope is illustrative only.'],
        },
        {
            'id': 'chassis',
            'name': 'EV Chassis / Structural Backbone',
            'status': 'BOM required',
            'status_tone': 'pending',
            'functional_unit': '1 Passenger 4-Wheeler EV chassis backbone',
            'boundary': 'Blocked until Gate 1 BOM is locked',
            'baseline_kgco2e': None,
            'improved_kgco2e': None,
            'reduction_pct': None,
            'materials': ['Steel (HSLA, AHSS, HRPO)', 'Aluminium'],
            'summary': '7 candidate Indian steel grades and FY24 production-route factors available, but component footprint cannot be calculated without BOM mass.',
            'missing_requirements': [
                'Exact 4W EV chassis mass & grade-wise BOM (GAP-STL-001)',
                'Automotive stamping energy & scrap yield (GAP-STL-002)',
                'India-specific grade-level finished coil LCI (GAP-STL-003)',
                'Plant-to-OEM transport distances (GAP-STL-004)',
            ],
        },
        {
            'id': 'battery',
            'name': 'EV Battery Pack',
            'status': 'Partial assessment',
            'status_tone': 'partial',
            'functional_unit': '1 EV traction battery pack (kWh / kg basis pending)',
            'boundary': 'Material-level factors only (A1/precursor)',
            'baseline_kgco2e': None,
            'improved_kgco2e': None,
            'reduction_pct': None,
            'materials': ['Lithium', 'Graphite', 'Copper', 'Aluminium', 'Plastic'],
            'summary': 'Precursor material factors (Li2CO3, LiOH, Graphite BAM, Copper) are loaded; cell/pack BOM and assembly energy are missing.',
            'missing_requirements': [
                'Cell chemistry & pack Bill of Materials (cathode, electrolyte, separator, housing)',
                'Cell & pack manufacturing electricity consumption in India',
                'Battery pack end-of-life recycling/hydrometallurgical inventory',
            ],
        },
        {
            'id': 'tyres',
            'name': 'EV Tyres',
            'status': 'Partial assessment',
            'status_tone': 'partial',
            'functional_unit': '1 passenger EV tyre (mass BOM pending)',
            'boundary': 'Raw material EFs only (A1)',
            'baseline_kgco2e': None,
            'improved_kgco2e': None,
            'reduction_pct': None,
            'materials': ['Rubber (NR, SBR, PBR)', 'Plastic / Textile Cord', 'Steel Cord'],
            'summary': 'Rubber, carbon black, silica, and cord emission factors are loaded across 4 scenarios, but component mass BOM is unpopulated.',
            'missing_requirements': [
                'Verified passenger EV tyre Bill of Materials (kg per tyre)',
                'Curing / vulcanisation steam & electricity intensity',
                'Tyre wear / rolling resistance & Indian ELV retreading/pyrolysis data',
            ],
        },
    ]

    material_component_links = [
        {'component': 'EV Chassis / Backbone', 'status': 'BOM required', 'materials': [{'name': 'Steel', 'role': 'Primary structural rails, cross-members, AHSS/HSLA', 'data_status': 'Route & grade EFs loaded'}, {'name': 'Aluminium', 'role': 'Lightweighting extrusions/castings (generic BOM pending)', 'data_status': 'Wheel-only LCI loaded'}]},
        {'component': 'EV Battery Pack', 'status': 'Partial assessment', 'materials': [{'name': 'Lithium', 'role': 'Cathode precursor (Li2CO3 / LiOH)', 'data_status': 'Proxy EFs loaded'}, {'name': 'Graphite', 'role': 'Battery Anode Material (BAM)', 'data_status': 'Proxy EFs loaded'}, {'name': 'Copper', 'role': 'Current collector foil & busbars', 'data_status': 'Global/HCL EFs loaded'}, {'name': 'Plastic', 'role': 'Separator & module housing polymers', 'data_status': 'India/Proxy EFs loaded'}]},
        {'component': 'EV Tyres', 'status': 'Partial assessment', 'materials': [{'name': 'Rubber', 'role': 'NR, SBR, PBR, Carbon Black, Silica', 'data_status': 'Scenario EFs loaded'}, {'name': 'Plastic', 'role': 'Nylon/PET textile cord & additives', 'data_status': 'India/Proxy EFs loaded'}, {'name': 'Steel', 'role': 'Steel tyre cord & bead wire', 'data_status': 'Route EFs loaded'}]},
        {'component': 'Aluminium Alloy Wheel', 'status': 'Data available', 'materials': [{'name': 'Aluminium (Wheel)', 'role': '10.5 kg cast A356.2 alloy wheel (11.34 kg ingot w/ 8% loss)', 'data_status': 'Complete component LCA'}]},
    ]

    return {
        'material_lifecycle': material_lifecycle,
        'components': components,
        'material_component_links': material_component_links,
        'wheel_lca': wheel_details,
        'steel_routes': steel_details.get('production_routes', []),
        'steel_gaps_count': len(steel_details.get('missing_gaps', [])),
        'total_materials': len(materials),
    }
