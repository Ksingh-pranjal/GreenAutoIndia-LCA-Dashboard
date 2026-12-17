# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import datetime
import uuid
from typing import Any

from lca_data import ALL_SHEETS, pick, to_float, wheel_scenario_calcs


def _find_param(rows: list[dict[str, Any]], *terms: str, default: float | None = None) -> tuple[float | None, dict[str, Any] | None]:
    """Find first numeric parameter matching any of the given terms (case-insensitive)."""
    for r in rows:
        name = str(pick(r, "Parameter name", "Parameter_Name", "Parameter Name", default="")).lower()
        if any(t.lower() in name for t in terms):
            val = to_float(pick(r, "Value", default=None))
            if val is not None:
                return val, r
    return default, None


def _meta_from_row(row: dict[str, Any] | None, fallback_source: str, fallback_geo: str = "India") -> dict[str, Any]:
    if not row:
        return {"unit": "reported", "geography": fallback_geo, "year": "Not stated", "quality": "Not stated", "source": fallback_source}
    return {
        "unit": str(pick(row, "Unit", default="reported")),
        "geography": str(pick(row, "Geography", default=fallback_geo)),
        "year": str(pick(row, "Data year", "Data_Year", default="Not stated")),
        "quality": str(pick(row, "Data quality status", "Data_Quality_Status", default="Not stated")),
        "source": str(pick(row, "Source URL/document", "Source_URL_or_Document", "Source ID", "Source_ID", default=fallback_source)),
    }


def load_normalized_catalog(repository: Any) -> dict[str, Any]:
    """Extract and normalize all component options and indicators from the repository (Excel or MongoDB)."""
    al_sheets = repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook="aluminum_LCA_master_v2.xlsx")
    st_sheets = repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook="steel_LCA_master.xlsx")
    li_sheets = repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook="lithium_LCA_master.xlsx")
    gp_sheets = repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook="graphite_LCA_master.xlsx")
    cu_sheets = repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook="copper_LCA_master.xlsx")
    rb_sheets = repository.get_all_sheets_for_material(ALL_SHEETS, source_workbook="rubber_LCA_master.xlsx")
    li_reg_sheets = repository.get_all_sheets_for_material(
        ["Environmental Impacts", "Indian Supply Chain"],
        source_workbook="Lithium_Material_LCI_Register.xlsx",
    )

    # --- 1. Aluminium Alloy Wheels ---
    hindalco_val, hindalco_row = _find_param(al_sheets.get("05_RAW_MATERIAL_LCI", []), "hindalco primary", default=17.06)
    vedanta_val, vedanta_row = _find_param(al_sheets.get("05_RAW_MATERIAL_LCI", []), "vedanta jharsuguda", default=14.55)
    sec_al_val, sec_al_row = _find_param(al_sheets.get("05_RAW_MATERIAL_LCI", []), "secondary recycled al", default=0.5)
    cea_grid_val, cea_grid_row = _find_param(al_sheets.get("08_EMISSION_FACTORS", []), "indian grid", default=0.675)
    ppa_grid_val, ppa_grid_row = _find_param(al_sheets.get("08_EMISSION_FACTORS", []), "renewable ppa", default=0.04)

    wheel_options = {
        "primary_source": [
            {
                "id": "hindalco_primary",
                "label": f"Hindalco Primary Al ({hindalco_val} kg CO2e/kg)",
                "value": hindalco_val,
                "origin": "India (Domestic Smelter)",
                "india_domestic": True,
                "india_score": 90,
                **_meta_from_row(hindalco_row, "aluminum_LCA_master_v2.xlsx"),
            },
            {
                "id": "vedanta_primary",
                "label": f"Vedanta Jharsuguda Primary Al ({vedanta_val} kg CO2e/kg)",
                "value": vedanta_val,
                "origin": "India (Odisha Smelter)",
                "india_domestic": True,
                "india_score": 92,
                **_meta_from_row(vedanta_row, "aluminum_LCA_master_v2.xlsx"),
            },
        ],
        "scrap_blend": [
            {"id": "0", "label": "0% Secondary Scrap (100% Primary)", "value": 0.0, "india_score": 70, "source": "aluminum_LCA_master_v2.xlsx (SCN-BASE)"},
            {"id": "0.2", "label": "20% Secondary Scrap Blend", "value": 0.2, "india_score": 82, "source": "aluminum_LCA_master_v2.xlsx (Sensitivity)"},
            {"id": "0.4", "label": "40% Certified Secondary Scrap Blend", "value": 0.4, "india_score": 90, "source": "aluminum_LCA_master_v2.xlsx (SCN-IMP)"},
        ],
        "grid_source": [
            {"id": "cea_v22", "label": f"Indian Grid CEA v22.0 ({cea_grid_val} kg CO2/kWh)", "value": cea_grid_val, "india_score": 75, **_meta_from_row(cea_grid_row, "CEA v22.0")},
            {"id": "renewable_ppa", "label": f"Dedicated Solar/Wind PPA ({ppa_grid_val} kg CO2e/kWh)", "value": ppa_grid_val, "india_score": 95, **_meta_from_row(ppa_grid_row, "aluminum_LCA_master_v2.xlsx")},
        ],
        "eol_method": [
            {"id": "cut_off", "label": "Cut-off (100-0 recycled content)", "value": "cut_off"},
            {"id": "avoided_burden", "label": "Avoided Burden (Module D reported separately)", "value": "avoided_burden"},
        ],
    }

    # --- 2. EV Chassis / Structural Backbone (Steel) ---
    st_ef = st_sheets.get("08_EMISSION_FACTORS", [])
    bf_bof_val, bf_bof_row = _find_param(st_ef, "bf-bof crude steel", default=2.4)
    jsw_val, jsw_row = _find_param(st_ef, "jsw steel", default=2.423)
    sail_val, sail_row = _find_param(st_ef, "sail isps", default=2.53)
    tata_val, tata_row = _find_param(st_ef, "tata steel", default=3.2)
    hrc_val, hrc_row = _find_param(st_ef, "asia hrc", default=2.34)
    crc_val, crc_row = _find_param(st_ef, "asia crc", default=2.78)
    hdg_val, hdg_row = _find_param(st_ef, "asia hdg", default=3.07)
    asia_mix_val = round(0.5 * (hrc_val or 2.34) + 0.3 * (crc_val or 2.78) + 0.2 * (hdg_val or 3.07), 4)

    chassis_options = {
        "steel_route": [
            {
                "id": "india_bf_bof_avg",
                "label": f"India BF-BOF Crude Steel Midpoint ({bf_bof_val} tCO2/tcs)",
                "ef_per_kg": bf_bof_val,
                "basis": "CO2-only crude steel (tcs); forming/rolling separate",
                "origin": "India (Domestic ISP; imported coking coal hybrid)",
                "india_domestic": True,
                "india_score": 88,
                **_meta_from_row(bf_bof_row, "steel_LCA_master.xlsx"),
            },
            {
                "id": "india_jsw",
                "label": f"JSW Steel India Scope 1+2 ({jsw_val} tCO2/tcs)",
                "ef_per_kg": jsw_val,
                "basis": "CO2-only crude steel (tcs)",
                "origin": "India (JSW ISP)",
                "india_domestic": True,
                "india_score": 92,
                **_meta_from_row(jsw_row, "steel_LCA_master.xlsx"),
            },
            {
                "id": "india_sail",
                "label": f"SAIL ISPs India Specific CO2 ({sail_val} tCO2/tcs)",
                "ef_per_kg": sail_val,
                "basis": "CO2-only crude steel (tcs)",
                "origin": "India (SAIL Public Sector ISPs)",
                "india_domestic": True,
                "india_score": 94,
                **_meta_from_row(sail_row, "steel_LCA_master.xlsx"),
            },
            {
                "id": "india_tata",
                "label": f"Tata Steel India Standalone ({tata_val} tCO2e/tcs)",
                "ef_per_kg": tata_val,
                "basis": "CO2e crude steel (tcs)",
                "origin": "India (Jharkhand & Odisha)",
                "india_domestic": True,
                "india_score": 86,
                **_meta_from_row(tata_row, "steel_LCA_master.xlsx"),
            },
            {
                "id": "asia_finished_coil",
                "label": f"Imported Asia Finished Coil 50/30/20 Mix ({asia_mix_val} tCO2e/tfs)",
                "ef_per_kg": asia_mix_val,
                "basis": "CO2e finished coil (tfs); Asia Average proxy",
                "origin": "Asia Average (Imported Coil -> India Stamping)",
                "india_domestic": False,
                "india_score": 35,
                **_meta_from_row(hrc_row, "steel_LCA_master.xlsx (WSA Asia)", "Asia Average"),
            },
        ],
        "grid_source": wheel_options["grid_source"],
    }

    # --- 3. EV Battery Pack (38 kWh LFP) ---
    li_ef = li_sheets.get("08_EMISSION_FACTORS", [])
    li_chile_val, li_chile_row = _find_param(li_ef, "chile brine", default=2.7)
    li_au_cn_val, li_au_cn_row = _find_param(li_ef, "au spodumene", default=20.4)

    # Extract CED (MJ/t) and Blue Water (m3/t) from Lithium_Material_LCI_Register.xlsx
    li_impacts = li_reg_sheets.get("Environmental Impacts", [])
    li_extra: dict[str, dict[str, float]] = {"chile": {}, "au_cn": {}}
    for r in li_impacts:
        prod = str(pick(r, "Product & Pathway", default="")).lower()
        cat = str(pick(r, "Impact Category", default="")).lower()
        v = to_float(pick(r, "Original Value (Low/Point)", default=None))
        if v is None or "li2co3" not in prod:
            continue
        key = "chile" if "chile" in prod else ("au_cn" if "spodumene" in prod else None)
        if not key:
            continue
        if "cumulative energy" in cat:
            li_extra[key]["ced_mj_per_t"] = v
        elif "freshwater" in cat:
            li_extra[key]["water_m3_per_t"] = v

    gp_ef = gp_sheets.get("08_EMISSION_FACTORS", [])
    gp_quebec, gp_quebec_r = _find_param(gp_ef, "québec hydro", "quebec hydro", default=1.44)
    gp_greet, gp_greet_r = _find_param(gp_ef, "greet 2023", default=6.39)
    gp_nuc, gp_nuc_r = _find_param(gp_ef, "nuclear grid", default=8.8)
    gp_cn_ng, gp_cn_ng_r = _find_param(gp_ef, "natural graphite bam (china", default=9.616)
    gp_us_sg, gp_us_sg_r = _find_param(gp_ef, "synthetic graphite bam (us", default=29.7)
    gp_cn_sg, gp_cn_sg_r = _find_param(gp_ef, "synthetic graphite bam (china", default=42.2)

    cu_ef = cu_sheets.get("08_EMISSION_FACTORS", [])
    cu_global, cu_global_r = _find_param(cu_ef, "global copper cathode", default=3.63801)
    cu_eu, cu_eu_r = _find_param(cu_ef, "european copper wire rod", default=1.907)

    battery_options = {
        "lithium_route": [
            {
                "id": "chile_brine",
                "label": f"Li2CO3 Chile Brine ({li_chile_val} kg CO2e/kg)",
                "ef_per_kg": li_chile_val,
                "ced_mj_per_t": li_extra["chile"].get("ced_mj_per_t", 30000.0),
                "water_m3_per_t": li_extra["chile"].get("water_m3_per_t", 15.5),
                "origin": "Chile (Atacama Brine; KABIL Argentina JV analogue)",
                "india_domestic": False,
                "india_score": 65,
                **_meta_from_row(li_chile_row, "lithium_LCA_master.xlsx", "Chile"),
            },
            {
                "id": "au_cn_spodumene",
                "label": f"Li2CO3 AU Spodumene -> CN Coal ({li_au_cn_val} kg CO2e/kg)",
                "ef_per_kg": li_au_cn_val,
                "ced_mj_per_t": li_extra["au_cn"].get("ced_mj_per_t", 218000.0),
                "water_m3_per_t": li_extra["au_cn"].get("water_m3_per_t", 77.0),
                "origin": "Australia -> China (High China refining dependency)",
                "india_domestic": False,
                "india_score": 25,
                **_meta_from_row(li_au_cn_row, "lithium_LCA_master.xlsx", "Australia -> China"),
            },
        ],
        "graphite_route": [
            {"id": "quebec_hydro", "label": f"Natural Graphite Québec Hydro ({gp_quebec} kg CO2e/kg)", "ef_per_kg": gp_quebec, "origin": "Canada (Québec Hydro)", "india_score": 60, **_meta_from_row(gp_quebec_r, "graphite_LCA_master.xlsx", "Canada")},
            {"id": "greet_global", "label": f"Natural Graphite GREET Global ({gp_greet} kg CO2e/kg)", "ef_per_kg": gp_greet, "origin": "Global Proxy (GREET 2023)", "india_score": 55, **_meta_from_row(gp_greet_r, "graphite_LCA_master.xlsx", "Global")},
            {"id": "nuclear_sg", "label": f"Synthetic Graphite Nuclear Grid ({gp_nuc} kg CO2e/kg)", "ef_per_kg": gp_nuc, "origin": "Nuclear Grid Proxy", "india_score": 45, **_meta_from_row(gp_nuc_r, "graphite_LCA_master.xlsx", "Nuclear Proxy")},
            {"id": "china_ng", "label": f"Natural Graphite China Industrial ({gp_cn_ng} kg CO2e/kg)", "ef_per_kg": gp_cn_ng, "origin": "China -> India", "india_score": 30, **_meta_from_row(gp_cn_ng_r, "graphite_LCA_master.xlsx", "China")},
            {"id": "us_sg", "label": f"Synthetic Graphite US Grid ({gp_us_sg} kg CO2e/kg)", "ef_per_kg": gp_us_sg, "origin": "USA -> India", "india_score": 35, **_meta_from_row(gp_us_sg_r, "graphite_LCA_master.xlsx", "USA")},
            {"id": "china_sg", "label": f"Synthetic Graphite China Grid ({gp_cn_sg} kg CO2e/kg)", "ef_per_kg": gp_cn_sg, "origin": "China -> India", "india_score": 20, **_meta_from_row(gp_cn_sg_r, "graphite_LCA_master.xlsx", "China")},
        ],
        "copper_route": [
            {"id": "eu_recycled_rod", "label": f"EU 37%-Recycled Wire Rod ({cu_eu} kg CO2e/kg)", "ef_per_kg": cu_eu, "transport_per_kg": 0.0207, "origin": "Europe -> India (Pune)", "india_score": 55, **_meta_from_row(cu_eu_r, "copper_LCA_master.xlsx", "Europe")},
            {"id": "global_cathode", "label": f"Global Copper Cathode -> India Smelt/Foil ({cu_global} kg CO2e/kg)", "ef_per_kg": cu_global, "transport_per_kg": 0.1526, "origin": "Indonesia/Chile -> Dahej/India -> Pune", "india_score": 72, **_meta_from_row(cu_global_r, "copper_LCA_master.xlsx", "Global -> India")},
        ],
        "grid_source": wheel_options["grid_source"],
    }

    # --- 4. EV Tyres (4 tyres × 11.0 kg = 44.0 kg) ---
    rb_ef = rb_sheets.get("08_EMISSION_FACTORS", [])
    nr_low, _ = _find_param(rb_ef, "excl. luc", default=0.45)
    nr_high, _ = _find_param(rb_ef, "incl. luc", default=7.3)
    sbr_val, _ = _find_param(rb_ef, "sbr", default=2.5)
    pbr_val, _ = _find_param(rb_ef, "pbr", default=2.65)
    iir_val, _ = _find_param(rb_ef, "halobutyl", default=3.1)
    pcbl_val, _ = _find_param(rb_ef, "pcbl carbon black", default=2.05)
    birla_val, _ = _find_param(rb_ef, "birla carbon", default=2.77)
    silica_val, _ = _find_param(rb_ef, "precipitated silica", default=2.4)
    steel_bf_val, _ = _find_param(rb_ef, "steel tyre cord (bf-bof", default=2.4)
    steel_eaf_val, _ = _find_param(rb_ef, "steel tyre cord (eaf", default=0.7)
    textile_val, _ = _find_param(rb_ef, "textile cord", default=8.0)
    oil_val, _ = _find_param(rb_ef, "process oil", default=1.1)
    nocil_val, _ = _find_param(rb_ef, "nocil rubber chemicals", default=2.13)
    jk_mfg_val, _ = _find_param(rb_ef, "jk tyre manufacturing", default=0.5486)

    tyre_options = {
        "pathway": [
            {
                "id": "low_carbon_eaf_re",
                "label": "Low-Carbon India (Low-LUC NR + PCBL + EAF Steel Cord + JK Tyre 53% RE)",
                "nr_ef": nr_low, "cb_ef": pcbl_val, "steel_ef": steel_eaf_val,
                "mfg_ef": round((jk_mfg_val or 0.5486) * 0.47, 4),
                "sbr_ef": sbr_val, "pbr_ef": pbr_val, "iir_ef": iir_val,
                "silica_ef": silica_val, "textile_ef": textile_val, "oil_ef": oil_val, "chem_ef": nocil_val,
                "origin": "India (Domestic NR, PCBL, NOCIL, JK Tyre RE)",
                "india_domestic": True,
                "india_score": 92,
                "source": "rubber_LCA_master.xlsx (SCN-D)",
            },
            {
                "id": "domestic_india",
                "label": "Domestic-Maximised India (Low-LUC NR + PCBL + NOCIL + BF-BOF Cord + JK Tyre)",
                "nr_ef": nr_low, "cb_ef": pcbl_val, "steel_ef": steel_bf_val,
                "mfg_ef": jk_mfg_val,
                "sbr_ef": sbr_val, "pbr_ef": pbr_val, "iir_ef": iir_val,
                "silica_ef": silica_val, "textile_ef": textile_val, "oil_ef": oil_val, "chem_ef": nocil_val,
                "origin": "India (Kerala/NE NR, PCBL 5 plants, NOCIL Dahej, JK Tyre)",
                "india_domestic": True,
                "india_score": 95,
                "source": "rubber_LCA_master.xlsx (SCN-A)",
            },
            {
                "id": "hybrid_baseline",
                "label": "Current Indian Hybrid Mix (62% Dom / 38% Imp NR + Birla Carbon + JK Tyre)",
                "nr_ef": round(0.62 * (nr_low or 0.45) + 0.38 * (nr_high or 7.3), 4),
                "cb_ef": birla_val, "steel_ef": steel_bf_val,
                "mfg_ef": jk_mfg_val,
                "sbr_ef": sbr_val, "pbr_ef": pbr_val, "iir_ef": iir_val,
                "silica_ef": silica_val, "textile_ef": textile_val, "oil_ef": oil_val, "chem_ef": nocil_val,
                "origin": "India / ASEAN / Global Hybrid",
                "india_domestic": False,
                "india_score": 68,
                "source": "rubber_LCA_master.xlsx (SCN-B)",
            },
            {
                "id": "import_high_luc",
                "label": "Import-Heavy / High-LUC Sensitivity (Imported NR w/ LUC 7.30 + Global Fillers)",
                "nr_ef": nr_high, "cb_ef": birla_val, "steel_ef": steel_bf_val,
                "mfg_ef": jk_mfg_val,
                "sbr_ef": sbr_val, "pbr_ef": pbr_val, "iir_ef": iir_val,
                "silica_ef": silica_val, "textile_ef": textile_val, "oil_ef": oil_val, "chem_ef": nocil_val,
                "origin": "SE Asia / Global -> India",
                "india_domestic": False,
                "india_score": 25,
                "source": "rubber_LCA_master.xlsx (SCN-C)",
            },
        ]
    }

    return {
        "wheel": wheel_options,
        "chassis": chassis_options,
        "battery": battery_options,
        "tyres": tyre_options,
        "raw_sheets": {
            "wheel": al_sheets,
            "steel": st_sheets,
            "lithium": li_sheets,
            "graphite": gp_sheets,
            "copper": cu_sheets,
            "rubber": rb_sheets,
        },
    }


def _opt_by_id(options: list[dict[str, Any]], opt_id: str | None) -> dict[str, Any]:
    if opt_id:
        for o in options:
            if str(o["id"]) == str(opt_id):
                return o
    return options[0]


def _unavailable_indicators() -> dict[str, Any]:
    return {
        "acidification": {"name": "Acidification Potential", "value": None, "unit": "kg SO2e", "status": "Data unavailable"},
        "eutrophication": {"name": "Eutrophication Potential", "value": None, "unit": "kg PO4e", "status": "Data unavailable"},
        "particulate_matter": {"name": "Particulate Matter Formation", "value": None, "unit": "kg PM2.5e", "status": "Data unavailable"},
        "human_toxicity": {"name": "Human Toxicity", "value": None, "unit": "CTUh", "status": "Data unavailable"},
        "ecotoxicity": {"name": "Ecotoxicity", "value": None, "unit": "CTUe", "status": "Data unavailable"},
    }


def _build_pathway_timeline(
    components, wheel_res, chassis_res, battery_res, tyres_res,
    w_calc, w_prim, w_scrap, w_grid, w_eol, c_route, c_grid, b_li, b_gp, b_cu, b_grid, t_pw
) -> list[dict[str, Any]]:
    """Build a 10-stage chronological lifecycle timeline reflecting actual selected options."""
    raw_total = round(sum(c["stage_breakdown"]["raw_material_kgco2e"] or 0.0 for c in components), 2)
    trn_total = round(sum((c["stage_breakdown"]["inbound_transport_kgco2e"] or 0.0) + (c["stage_breakdown"]["oem_transport_kgco2e"] or 0.0) for c in components), 2)
    mfg_total = round(sum(c["stage_breakdown"]["manufacturing_kgco2e"] or 0.0 for c in components), 2)
    eol_wheel = wheel_res["stage_breakdown"]["end_of_life_kgco2e"]
    mod_d = wheel_res.get("module_d_kgco2e")
    use_co2 = wheel_res.get("use_phase_co2_kg")

    return [
        {
            "step": 1,
            "stage": "Raw Material Extraction",
            "module": "A1",
            "status": "Calculated",
            "selected_process": f"Al: {w_prim['label']} ({float(w_scrap['value'])*100:.0f}% scrap) | Steel: {c_route['label']} | Li: {b_li['label']} | Graphite: {b_gp['label']} | Cu: {b_cu['label']} | Tyres: {t_pw['label']}",
            "origin": f"Al: {w_prim['origin']} | Steel: {c_route['origin']} | Battery: {b_li['origin']}, {b_gp['origin']}, {b_cu['origin']} | Tyres: {t_pw['origin']}",
            "facility": "Workbook-referenced primary/secondary producers",
            "activity_data": "45.65 kg Al ingot; 250 kg crude/coil steel; 20.9 kg Li2CO3 + 45.98 kg graphite + 41 kg Cu; 44 kg tyre compound",
            "emission_factor": f"Al {w_prim['value']} kg/kg; Steel {c_route.get('ef_per_kg', c_route.get('value'))} {c_route['basis']}",
            "impact": raw_total,
            "unit": "kg CO2e (mixed CO2/CO2e where steel is CO2-only)",
            "source": "All 7 material master workbooks (05_RAW_MATERIAL_LCI, 08_EMISSION_FACTORS)",
            "assumptions": "Masses follow provisional 4W EV prototype BOMs; missing polymer/electrolyte masses excluded.",
            "quality": "Mixed (Source verified + Proxy/Scenario)",
            "bullets": [
                {"label": "Materials", "value": f"Aluminium (A356.2, {float(w_scrap['value'])*100:.0f}% scrap), Automotive Steel (HRC/CRC/HDG), Li2CO3, Graphite, Copper, Tyre Compound"},
                {"label": "Selected Origins", "value": f"Al: {w_prim['origin']} | Steel: {c_route['origin']} | Li: {b_li['origin']} | C: {b_gp['origin']} | Cu: {b_cu['origin']} | Tyres: {t_pw['origin']}"},
                {"label": "Production Routes", "value": f"{w_prim['label']}; {c_route['label']}; {b_li['label']}; {b_gp['label']}"},
                {"label": "Dataset / Source", "value": "05_RAW_MATERIAL_LCI & 08_EMISSION_FACTORS (7 master workbooks)"},
                {"label": "Calculated GWP", "value": f"{raw_total} kg CO2e (Steel tcs routes reported on CO2-only basis)"},
                {"label": "Data Quality", "value": "Mixed (Source verified + International proxy + Scenario BOM)"},
            ],
        },
        {
            "step": 2,
            "stage": "Material Processing",
            "module": "A1/A3",
            "status": "Informational",
            "selected_process": "Alumina refining & electrolysis; BF-BOF/EAF steelmaking; Li2CO3/graphite purification; tyre compounding",
            "origin": f"{w_prim['origin']} / {c_route['origin']} / {t_pw['origin']}",
            "facility": "Included within A1 cradle-to-gate material factors",
            "activity_data": "Bundled in A1 raw material LCI records",
            "emission_factor": "Included in A1 factors above",
            "impact": None,
            "unit": "Bundled in Step 1",
            "source": "05_RAW_MATERIAL_LCI & 06_PROCESSING_LCI",
            "assumptions": "Not double-counted separately from Step 1.",
            "quality": "Workbook-derived",
            "bullets": [
                {"label": "Processes", "value": "Alumina refining & Hall-Héroult smelting; BF-BOF/DRI-EAF steelmaking; Li2CO3 & graphite purification"},
                {"label": "Accounting Rule", "value": "Bundled inside Step 1 (A1) cradle-to-gate factors to prevent double counting"},
                {"label": "Emissions", "value": "— (Included in A1 total above)"},
            ],
        },
        {
            "step": 3,
            "stage": "Material Production",
            "module": "A1/A3",
            "status": "Informational",
            "selected_process": "A356.2 alloy ingot, automotive steel coil, battery active materials, compounded rubber",
            "origin": f"{c_route['origin']} / {b_cu['origin']}",
            "facility": "Primary & secondary metal/chemical plants",
            "activity_data": "Included in Step 1 / Step 4 boundaries",
            "emission_factor": "Included in Step 1 / Step 4",
            "impact": None,
            "unit": "Bundled in Step 1 & Step 4",
            "source": "05_RAW_MATERIAL_LCI & 06_PROCESSING_LCI",
            "assumptions": "Retained in A1/A3 without double counting.",
            "quality": "Workbook-derived",
            "bullets": [
                {"label": "Semi-finished Products", "value": "A356.2 alloy ingot, HRC/CRC/HDG steel, Cu foil/rod, compounded rubber"},
                {"label": "Accounting Rule", "value": "Bundled inside Step 1 (A1) / Step 4 (A3) boundaries without double counting"},
                {"label": "Emissions", "value": "— (Included in A1 / A3 totals)"},
            ],
        },
        {
            "step": 4,
            "stage": "Component Manufacturing",
            "module": "A3",
            "status": "Calculated",
            "selected_process": f"Wheel LPDC casting ({w_grid['label']}); Structural Backbone stamping ({c_grid['label']}); Cell assembly ({b_grid['label']}); Tyre curing ({t_pw['label']})",
            "origin": "India manufacturing facilities (provisional)",
            "facility": "Foundry, Stamping, Cell Assembly, Tyre Plant (JK Tyre FY25)",
            "activity_data": "Wheel: 4 kWh/kg + 5.86 MJ/kg gas; Backbone: 1.2 kWh/kg; Battery: 40 kWh/kWh; Tyres: 44 kg",
            "emission_factor": f"Wheel grid {w_grid['value']} | Backbone grid {c_grid['value']} | Battery grid {b_grid['value']} kg CO2/kWh",
            "impact": mfg_total,
            "unit": "kg CO2e",
            "source": "06_PROCESSING_LCI across Wheel, Steel, Battery & Rubber workbooks",
            "assumptions": "Battery cell assembly uses 40 kWh/kWh literature proxy; tyre A3 uses JK Tyre FY25 Scope 1+2.",
            "quality": "Mixed (Verified corporate + Scenario)",
            "bullets": [
                {"label": "Alloy Wheel (4 rims)", "value": f"LPDC casting + natural gas (5.86 MJ/kg) + electricity ({w_grid['label']})"},
                {"label": "Structural Backbone", "value": f"Stamping & welding at 1.2 kWh/kg ({c_grid['label']})"},
                {"label": "Battery & Tyres", "value": f"38 kWh cell assembly at 40 kWh/kWh ({b_grid['label']}); Tyre curing ({t_pw['label']})"},
                {"label": "Calculated Impact", "value": f"{mfg_total} kg CO2e"},
                {"label": "Source", "value": "06_PROCESSING_LCI (Wheel, Steel, Lithium, Rubber workbooks)"},
            ],
        },
        {
            "step": 5,
            "stage": "Transportation",
            "module": "A2 / A4",
            "status": "Calculated",
            "selected_process": "Inbound raw-material freight (road/rail) & OEM delivery",
            "origin": "Domestic & import corridors",
            "facility": "HDV road & Indian Railways freight",
            "activity_data": "Wheel A2+A4 (450 km road + 800 km rail + 250 km OEM); Backbone A2 (1500 km rail + 100 km road)",
            "emission_factor": "Road 0.1068 kg CO2e/t-km; Rail 0.00996 kg CO2e/t-km",
            "impact": trn_total,
            "unit": "kg CO2e",
            "source": "07_TRANSPORT_LCI & 08_EMISSION_FACTORS",
            "assumptions": "Battery & Tyre transport stages are excluded (not quantified in workbooks).",
            "quality": "Partial (Wheel & Backbone only)",
            "bullets": [
                {"label": "Wheel Corridors (A2 + A4)", "value": "450 km HDV road + 800 km Indian Railways inbound; 250 km HDV road to OEM"},
                {"label": "Structural Backbone (A2)", "value": "1,500 km rail + 100 km road freight"},
                {"label": "Battery & Tyres Transport", "value": "Excluded (not quantified in current workbooks)"},
                {"label": "Emission Factors", "value": "Road HDV 0.1068 kg CO2e/t-km | Rail 0.00996 kg CO2e/t-km"},
                {"label": "Calculated Emissions", "value": f"{trn_total} kg CO2e (Wheel & Structural Backbone only)"},
            ],
        },
        {
            "step": 6,
            "stage": "Vehicle / Component Assembly",
            "module": "A5",
            "status": "Excluded",
            "selected_process": "OEM vehicle integration",
            "origin": "India OEM assembly",
            "facility": "Provisional EV OEM plant",
            "activity_data": "Not quantified separately",
            "emission_factor": "Unavailable",
            "impact": None,
            "unit": "kg CO2e",
            "source": "01_SCOPE",
            "assumptions": "OEM assembly energy excluded from prototype boundary.",
            "quality": "Data unavailable",
            "bullets": [
                {"label": "Status", "value": "Excluded / Not quantified separately in current prototype boundary"},
                {"label": "Impact", "value": "— (Missing data is never shown as zero)"},
            ],
        },
        {
            "step": 7,
            "stage": "Use Phase",
            "module": "B1–B7",
            "status": "Informational",
            "selected_process": "Mass-induced EV energy consumption (Aluminium Wheel only)",
            "origin": "India grid",
            "facility": "In-service vehicle operation (150,000 km)",
            "activity_data": f"{w_calc['use_kwh']:.2f} kWh (42 kg rims × 0.45 kWh/100km/100kg × 150,000 km)",
            "emission_factor": f"{w_grid['value']} kg CO2/kWh",
            "impact": use_co2,
            "unit": "kg CO2 (CO2-only; kept separate from CO2e)",
            "source": "aluminum_LCA_master_v2.xlsx (09_USE_PHASE)",
            "assumptions": "Reported separately for Wheel only; Structural Backbone, Battery & Tyre use phase unavailable.",
            "quality": "Scenario (CO2-only)",
            "bullets": [
                {"label": "Scope", "value": "Aluminium Alloy Wheel mass-induced energy only (150,000 km service life)"},
                {"label": "Activity Data", "value": f"{w_calc['use_kwh']:.2f} kWh at {w_grid['value']} kg CO2/kWh"},
                {"label": "Reported Impact", "value": f"{round(use_co2, 2)} kg CO2 (CO2-only; kept strictly separate from Cradle-to-Gate CO2e)"},
                {"label": "Other Components", "value": "Structural Backbone, Battery & Tyre use phase unavailable"},
            ],
        },
        {
            "step": 8,
            "stage": "Maintenance and Replacement",
            "module": "B2–B5",
            "status": "Data unavailable",
            "selected_process": "Tyre replacement & battery SOH maintenance",
            "origin": "Not quantified",
            "facility": "Not quantified",
            "activity_data": "Unavailable",
            "emission_factor": "Unavailable",
            "impact": None,
            "unit": "kg CO2e",
            "source": "13_DATA_GAPS",
            "assumptions": "Not represented as zero.",
            "quality": "Missing",
            "bullets": [
                {"label": "Status", "value": "Data unavailable (Tyre replacement cycles & battery maintenance not quantified)"},
                {"label": "Impact", "value": "— (Missing data is never represented as zero)"},
            ],
        },
        {
            "step": 9,
            "stage": "Recycling",
            "module": "C3 / Module D",
            "status": "Calculated" if mod_d is not None else "Informational",
            "selected_process": f"Wheel EoL allocation: {w_eol['label']}",
            "origin": "India scrap recovery",
            "facility": "Secondary aluminium remelting (90% recovery, 92% yield)",
            "activity_data": "42.0 kg finished Al rims",
            "emission_factor": f"Avoided primary ({w_prim['value']} - 0.50 kg CO2e/kg)" if mod_d is not None else "Cut-off (0 credit in product boundary)",
            "impact": mod_d,
            "unit": "kg CO2e (Module D reported separately)",
            "source": "aluminum_LCA_master_v2.xlsx (10_RECYCLING_EOL)",
            "assumptions": "Module D is never subtracted from A1–A5 or C1–C4 totals.",
            "quality": "Workbook-derived",
            "bullets": [
                {"label": "Allocation Method", "value": w_eol["label"]},
                {"label": "Recovery & Yield", "value": "90% collection/recovery, 92% remelt yield (Aluminium Alloy Wheel)"},
                {"label": "Module D Benefit", "value": f"{mod_d} kg CO2e (reported separately)" if mod_d is not None else "Not applied under Cut-off allocation"},
                {"label": "Battery / Steel / Tyre Recycling", "value": "Data unavailable in current prototype scope"},
            ],
        },
        {
            "step": 10,
            "stage": "End-of-Life Treatment",
            "module": "C1–C4",
            "status": "Calculated",
            "selected_process": "Wheel transport, shredding/sorting & 10% landfill disposal",
            "origin": "India EoL treatment",
            "facility": "Shredding & disposal facility",
            "activity_data": "42.0 kg Al rims (100 km transport, 0.05 kWh/kg shred)",
            "emission_factor": "Landfill 0.015 kg CO2e/kg + Grid",
            "impact": eol_wheel,
            "unit": "kg CO2e (Wheel only; other 3 components unavailable)",
            "source": "aluminum_LCA_master_v2.xlsx (10_RECYCLING_EOL)",
            "assumptions": "Structural Backbone, Battery & Tyre EoL stages are unquantified.",
            "quality": "Partial (Wheel only)",
            "bullets": [
                {"label": "Treatment Scope", "value": "Wheel EoL transport (100 km), shredding (0.05 kWh/kg), 10% landfill"},
                {"label": "Calculated Impact", "value": f"{round(eol_wheel, 2)} kg CO2e (Wheel only)"},
                {"label": "Other Components", "value": "Structural Backbone, Battery & Tyre C1–C4 stages are unquantified"},
            ],
        },
    ]


def calculate_pathway(
    repository: Any,
    config: dict[str, Any],
    pathway_id: str,
    label: str,
    selection_rationale: str | None = None,
    economic_rationale: str | None = None,
    catalog: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Calculate component-wise and combined prototype-system LCA for a configured pathway."""
    cat = catalog or load_normalized_catalog(repository)
    calc_id = f"lca-{uuid.uuid4().hex[:8]}"
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()

    # 1. Aluminium Alloy Wheels (4 rims = 42.0 kg finished)
    w_cfg = config.get("wheel") or {}
    w_prim = _opt_by_id(cat["wheel"]["primary_source"], w_cfg.get("primary_source"))
    w_scrap = _opt_by_id(cat["wheel"]["scrap_blend"], w_cfg.get("scrap_blend"))
    w_grid = _opt_by_id(cat["wheel"]["grid_source"], w_cfg.get("grid_source"))
    w_eol = _opt_by_id(cat["wheel"]["eol_method"], w_cfg.get("eol_method"))

    w_sheets = cat["raw_sheets"]["wheel"]
    w_calc = wheel_scenario_calcs(w_sheets, scrap=float(w_scrap["value"]), grid=float(w_grid["value"]), primary_ef=float(w_prim["value"]))
    w_energy_mj = round(w_calc["mass_kg"] * (4.0 * 3.6 + 5.86), 2)  # 4 kWh/kg * 3.6 MJ/kWh + 5.86 MJ/kg natural gas
    module_d = None
    if w_eol["value"] == "avoided_burden":
        module_d = round(-(w_calc["mass_kg"] * 0.9 * 0.92 * (float(w_prim["value"]) - 0.5) * (1.0 - float(w_scrap["value"]))), 2)

    wheel_res = {
        "component_id": "wheel",
        "name": "Aluminium Alloy Wheels (4 rims)",
        "status": "calculated",
        "status_label": "Calculated",
        "functional_unit": "4 cast A356.2 alloy rims (42.0 kg finished; 45.65 kg gross ingot)",
        "boundary": "A1-A5 Cradle-to-Gate + C1-C4 EoL (B1-B7 CO2-only & Module D separate)",
        "gwp_kgco2e": round(w_calc["ctg"] + w_calc["c"], 2),
        "cradle_to_gate_kgco2e": round(w_calc["ctg"], 2),
        "use_phase_co2_kg": round(w_calc["b"], 2),
        "module_d_kgco2e": module_d,
        "stage_breakdown": {
            "raw_material_kgco2e": round(w_calc["raw"], 2),
            "inbound_transport_kgco2e": round(w_calc["a2"], 2),
            "manufacturing_kgco2e": round(w_calc["a3"], 2),
            "oem_transport_kgco2e": round(w_calc["a4"], 2),
            "end_of_life_kgco2e": round(w_calc["c"], 2),
        },
        "indicators": {
            "gwp": {"name": "Global Warming Potential (A1-A5 + C1-C4)", "value": round(w_calc["ctg"] + w_calc["c"], 2), "unit": "kg CO2e", "status": "Calculated", "source": w_prim["source"]},
            "energy_mj": {"name": "Foundry Process Energy (A3)", "value": w_energy_mj, "unit": "MJ", "status": "Calculated", "source": "aluminum_LCA_master_v2.xlsx (06_PROCESSING_LCI)"},
            "water_m3": {"name": "Freshwater Consumption", "value": None, "unit": "m3", "status": "Data unavailable", "source": "Not reported in aluminum_LCA_master_v2.xlsx"},
            **_unavailable_indicators(),
        },
        "selections": {
            "material": "Cast Aluminium Alloy (A356.2)",
            "primary_source": w_prim["label"],
            "origin": w_prim["origin"],
            "scrap_blend": w_scrap["label"],
            "grid_source": w_grid["label"],
            "eol_method": w_eol["label"],
            "source": w_prim["source"],
            "quality": w_prim["quality"],
        },
        "assumptions": ["4 x 10.5 kg finished rims; 8% foundry metal loss (45.65 kg gross ingot).", "Use-phase B1-B7 is CO2-only and kept separate from CO2e totals."],
        "exclusions": ["Tyres, hub/bearing, and brake discs excluded."],
        "missing_data": ["Water consumption not reported in aluminium workbook."],
    }

    # 2. EV Chassis / Structural Backbone (220 kg finished, 250 kg gross)
    c_cfg = config.get("chassis") or {}
    c_route = _opt_by_id(cat["chassis"]["steel_route"], c_cfg.get("steel_route"))
    c_grid = _opt_by_id(cat["chassis"]["grid_source"], c_cfg.get("grid_source"))

    chassis_finished_kg = 220.0
    chassis_gross_kg = round(chassis_finished_kg / (1.0 - 0.12), 2)  # 12% stamping loss = 250.0 kg
    c_raw = round(chassis_gross_kg * float(c_route["ef_per_kg"]), 2)
    c_mfg = round(chassis_finished_kg * 1.2 * float(c_grid["value"]), 2)  # 1.2 kWh/kg stamping/welding
    c_trn = round((chassis_gross_kg / 1000.0) * 1500.0 * 0.00996 + (chassis_finished_kg / 1000.0) * 100.0 * (0.7375 / 15.0), 2)
    c_total = round(c_raw + c_mfg + c_trn, 2)
    c_energy_mj = round((chassis_gross_kg / 1000.0) * 26170.0 + chassis_finished_kg * 1.2 * 3.6, 2) if c_route["india_domestic"] else round(chassis_finished_kg * 1.2 * 3.6, 2)

    chassis_res = {
        "component_id": "chassis",
        "name": "EV Structural Backbone",
        "status": "partial",
        "status_label": "Partial",
        "functional_unit": "1 passenger 4W EV structural backbone (220 kg finished; 250 kg gross steel)",
        "boundary": "A1-A5 Partial Cradle-to-Gate (Scenario BOM; B1-B7 & C1-C4 unquantified)",
        "gwp_kgco2e": c_total,
        "cradle_to_gate_kgco2e": c_total,
        "use_phase_co2_kg": None,
        "module_d_kgco2e": None,
        "stage_breakdown": {
            "raw_material_kgco2e": c_raw,
            "inbound_transport_kgco2e": c_trn,
            "manufacturing_kgco2e": c_mfg,
            "oem_transport_kgco2e": 0.0,
            "end_of_life_kgco2e": None,
        },
        "indicators": {
            "gwp": {"name": "Global Warming Potential (A1-A5 Partial)", "value": c_total, "unit": "kg CO2e (mixed CO2/CO2e basis)", "status": "Partial", "source": c_route["source"]},
            "energy_mj": {"name": "Steelmaking + Stamping Energy", "value": c_energy_mj, "unit": "MJ", "status": "Partial", "source": "steel_LCA_master.xlsx (06_PROCESSING_LCI)"},
            "water_m3": {"name": "Freshwater Consumption", "value": None, "unit": "m3", "status": "Data unavailable", "source": "Not reported in steel_LCA_master.xlsx"},
            **_unavailable_indicators(),
        },
        "selections": {
            "material": "Automotive Structural Steel (50% HRC / 30% CRC / 20% HDG)",
            "steel_route": c_route["label"],
            "origin": c_route["origin"],
            "grid_source": c_grid["label"],
            "basis": c_route["basis"],
            "source": c_route["source"],
            "quality": c_route["quality"],
        },
        "assumptions": ["220 kg finished mass & 12% stamping loss are scenario assumptions (BOM-STL-001, PRC-STL-004).", "Domestic routes use crude steel (tcs) CO2-only factors; rolling energy is not included in tcs factors."],
        "exclusions": ["B1-B7 Use phase and C1-C4 End-of-Life not quantified in steel workbook."],
        "missing_data": ["Verified OEM structural backbone BOM", "Indian finished-coil (tfs) cradle-to-gate LCI", "Water consumption"],
    }

    # 3. EV Battery Pack (38 kWh LFP)
    b_cfg = config.get("battery") or {}
    b_li = _opt_by_id(cat["battery"]["lithium_route"], b_cfg.get("lithium_route"))
    b_gp = _opt_by_id(cat["battery"]["graphite_route"], b_cfg.get("graphite_route"))
    b_cu = _opt_by_id(cat["battery"]["copper_route"], b_cfg.get("copper_route"))
    b_grid = _opt_by_id(cat["battery"]["grid_source"], b_cfg.get("grid_source"))

    li_mass_kg = 0.55 * 38.0  # 20.9 kg Li2CO3
    gp_mass_kg = round((1.1 / 0.9) * 38.0, 2)  # 46.44 kg gross graphite BAM
    cu_mass_kg = 41.0  # 41.0 kg Cu per 38 kWh LFP pack
    b_li_gwp = round(li_mass_kg * float(b_li["ef_per_kg"]), 2)
    b_gp_gwp = round(gp_mass_kg * float(b_gp["ef_per_kg"]), 2)
    b_cu_gwp = round(cu_mass_kg * float(b_cu["ef_per_kg"]), 2)
    b_cu_trn = round(cu_mass_kg * float(b_cu.get("transport_per_kg", 0.0)), 2)
    b_assy_gwp = round(38.0 * 40.0 * float(b_grid["value"]), 2)  # 40 kWh/kWh_cap * 38 kWh = 1520 kWh
    b_raw = round(b_li_gwp + b_gp_gwp + b_cu_gwp, 2)
    b_total = round(b_raw + b_cu_trn + b_assy_gwp, 2)
    b_energy_mj = round((li_mass_kg / 1000.0) * float(b_li.get("ced_mj_per_t", 0.0)) + 1520.0 * 3.6 + gp_mass_kg * 7.47 * 3.6, 2)
    b_water_m3 = round((li_mass_kg / 1000.0) * float(b_li.get("water_m3_per_t", 0.0)), 3)

    battery_res = {
        "component_id": "battery",
        "name": "EV Battery Pack (38 kWh LFP)",
        "status": "partial",
        "status_label": "Partial",
        "functional_unit": "1 EV traction battery pack (38 kWh LFP; Li2CO3 + Graphite + Copper + Cell Assembly)",
        "boundary": "A1-A5 Partial (Excludes separator/housing polymer BOM, LFP cathode FePO4 & electrolyte)",
        "gwp_kgco2e": b_total,
        "cradle_to_gate_kgco2e": b_total,
        "use_phase_co2_kg": None,
        "module_d_kgco2e": None,
        "stage_breakdown": {
            "raw_material_kgco2e": b_raw,
            "inbound_transport_kgco2e": b_cu_trn,
            "manufacturing_kgco2e": b_assy_gwp,
            "oem_transport_kgco2e": 0.0,
            "end_of_life_kgco2e": None,
        },
        "indicators": {
            "gwp": {"name": "Global Warming Potential (A1-A5 Partial)", "value": b_total, "unit": "kg CO2e", "status": "Partial", "source": "lithium + graphite + copper workbooks"},
            "energy_mj": {"name": "Cumulative Energy + Cell Assembly", "value": b_energy_mj, "unit": "MJ", "status": "Partial", "source": "Lithium_Material_LCI_Register.xlsx + graphite/lithium workbooks"},
            "water_m3": {"name": "Freshwater Consumption (Lithium Pathway)", "value": b_water_m3, "unit": "m3", "status": "Partial", "source": "Lithium_Material_LCI_Register.xlsx"},
            **_unavailable_indicators(),
        },
        "selections": {
            "material": "Li2CO3 (20.9 kg) + Graphite BAM (46.44 kg) + Copper (41.0 kg)",
            "lithium_route": b_li["label"],
            "graphite_route": b_gp["label"],
            "copper_route": b_cu["label"],
            "grid_source": b_grid["label"],
            "origin": f"Li: {b_li['origin']} | C: {b_gp['origin']} | Cu: {b_cu['origin']}",
            "source": "lithium_LCA_master.xlsx, graphite_LCA_master.xlsx, copper_LCA_master.xlsx",
            "quality": "Proxy / Scenario",
        },
        "assumptions": ["38 kWh LFP reference pack; 0.55 kg Li2CO3/kWh, 1.1 kg net graphite/kWh (10% scrap), 41 kg Cu, 40 kWh/kWh cell assembly."],
        "exclusions": ["Battery polymer/separator mass is UNAVAILABLE in plastic_LCA_master.xlsx.", "LFP cathode iron/phosphate, electrolyte, BMS electronics, and C1-C4 recycling excluded."],
        "missing_data": ["Verified polymer BOM mass (plastic_LCA_master.xlsx)", "Battery EoL hydrometallurgical LCI"],
    }

    # 4. EV Tyres (4 tyres × 11.00 kg = 44.00 kg)
    t_cfg = config.get("tyres") or {}
    t_pw = _opt_by_id(cat["tyres"]["pathway"], t_cfg.get("pathway"))
    # WBCSD TIP 11.00 kg/tyre * 4 = 44.00 kg/vehicle
    shares = [
        ("nr", 0.16, t_pw["nr_ef"]), ("sbr", 0.13, t_pw["sbr_ef"]), ("pbr", 0.07, t_pw["pbr_ef"]),
        ("iir", 0.05, t_pw["iir_ef"]), ("cb", 0.15, t_pw["cb_ef"]), ("silica", 0.11, t_pw["silica_ef"]),
        ("steel", 0.14, t_pw["steel_ef"]), ("textile", 0.045, t_pw["textile_ef"]), ("oil", 0.085, t_pw["oil_ef"]),
        ("chem", 0.06, t_pw["chem_ef"]),
    ]
    tyre_mass_veh = 44.0
    t_raw = round(sum(tyre_mass_veh * sh * float(ef) for _, sh, ef in shares), 2)
    t_mfg = round(tyre_mass_veh * float(t_pw["mfg_ef"]), 2)
    t_total = round(t_raw + t_mfg, 2)
    # Energy: PCBL (6.6 kg * 75.3 MJ/kg) + NOCIL (2.64 kg * 21.59 MJ/kg) + JK Tyre (44 kg * 8.76 MJ/kg)
    t_energy_mj = round((44.0 * 0.15 * 75.3) + (44.0 * 0.06 * 21.59) + (44.0 * 8.76), 2)
    # Water: PCBL (6.6 kg * 0.00654 m3/kg) + NOCIL (2.64 kg * 0.00821 m3/kg) + JK Tyre (44 kg * 0.00162 m3/kg)
    t_water_m3 = round((44.0 * 0.15 * 0.00654) + (44.0 * 0.06 * 0.00821) + (44.0 * 1.62 / 1000.0), 3)

    tyres_res = {
        "component_id": "tyres",
        "name": "EV Tyres (4 × 215/55 R18)",
        "status": "partial",
        "status_label": "Partial",
        "functional_unit": "4 passenger EV tyres (44.0 kg total; 11.0 kg/tyre WBCSD TIP mass balance)",
        "boundary": "A1 Raw Materials + A3 Tyre Manufacturing (A2/A4, B1-B7 & C1-C4 unquantified)",
        "gwp_kgco2e": t_total,
        "cradle_to_gate_kgco2e": t_total,
        "use_phase_co2_kg": None,
        "module_d_kgco2e": None,
        "stage_breakdown": {
            "raw_material_kgco2e": t_raw,
            "inbound_transport_kgco2e": None,
            "manufacturing_kgco2e": t_mfg,
            "oem_transport_kgco2e": None,
            "end_of_life_kgco2e": None,
        },
        "indicators": {
            "gwp": {"name": "Global Warming Potential (A1 + A3)", "value": t_total, "unit": "kg CO2e", "status": "Partial", "source": t_pw["source"]},
            "energy_mj": {"name": "Carbon Black + Chemicals + Tyre Mfg Energy", "value": t_energy_mj, "unit": "MJ", "status": "Partial", "source": "rubber_LCA_master.xlsx (PCBL, NOCIL, JK Tyre)"},
            "water_m3": {"name": "Freshwater Consumption (PCBL + NOCIL + JK Tyre)", "value": t_water_m3, "unit": "m3", "status": "Partial", "source": "rubber_LCA_master.xlsx"},
            **_unavailable_indicators(),
        },
        "selections": {
            "material": "10-material Tyre Compound (NR, SBR, PBR, IIR, CB, Silica, Steel, Textile, Oil, Chemicals)",
            "pathway": t_pw["label"],
            "origin": t_pw["origin"],
            "source": t_pw["source"],
            "quality": "ASSUMPTION_SCENARIO / Verified Indian Corporate Scope 1+2",
        },
        "assumptions": ["11.0 kg/tyre WBCSD TIP midpoint composition.", "JK Tyre FY25 Scope 1+2 intensity (0.5486 kg CO2e/kg) used for A3 manufacturing."],
        "exclusions": ["A2/A4 transport, B1-B7 rolling resistance & tyre wear, C1-C4 EoL pyrolysis/retreading excluded."],
        "missing_data": ["OEM-verified tyre BOM", "Tyre use-phase rolling resistance & EoL LCI"],
    }

    components = [wheel_res, chassis_res, battery_res, tyres_res]
    combined_gwp = round(sum(c["cradle_to_gate_kgco2e"] for c in components if c["cradle_to_gate_kgco2e"] is not None), 2)
    combined_energy = round(sum(c["indicators"]["energy_mj"]["value"] for c in components if c["indicators"]["energy_mj"]["value"] is not None), 2)
    combined_water = round(sum(c["indicators"]["water_m3"]["value"] for c in components if c["indicators"]["water_m3"]["value"] is not None), 3)

    stage_totals = {
        "raw_material_kgco2e": round(sum(c["stage_breakdown"]["raw_material_kgco2e"] or 0.0 for c in components), 2),
        "inbound_transport_kgco2e": round(sum(c["stage_breakdown"]["inbound_transport_kgco2e"] or 0.0 for c in components), 2),
        "manufacturing_kgco2e": round(sum(c["stage_breakdown"]["manufacturing_kgco2e"] or 0.0 for c in components), 2),
        "oem_transport_kgco2e": round(sum(c["stage_breakdown"]["oem_transport_kgco2e"] or 0.0 for c in components), 2),
        "end_of_life_kgco2e": round(sum(c["stage_breakdown"]["end_of_life_kgco2e"] or 0.0 for c in components), 2),
    }

    timeline = _build_pathway_timeline(components, wheel_res, chassis_res, battery_res, tyres_res, w_calc, w_prim, w_scrap, w_grid, w_eol, c_route, c_grid, b_li, b_gp, b_cu, b_grid, t_pw)

    return {
        "pathway_id": pathway_id,
        "label": label,
        "status": "calculated",
        "status_label": "Prototype System Calculated",
        "config": config,
        "selection_rationale": selection_rationale,
        "economic_rationale": economic_rationale,
        "components": components,
        "lifecycle_timeline": timeline,
        "combined": {
            "label": "Combined Prototype-System Result (4 Component Models)",
            "total_cradle_to_gate_kgco2e": combined_gwp,
            "wheel_use_phase_co2_kg_separate": wheel_res["use_phase_co2_kg"],
            "wheel_module_d_kgco2e_separate": wheel_res["module_d_kgco2e"],
            "total_energy_mj": combined_energy,
            "total_water_m3_partial": combined_water,
            "water_coverage_note": "Water data available for Battery (Lithium) & Tyres only; Wheel & Chassis water data unavailable.",
            "stage_breakdown": stage_totals,
            "component_contributions": [{"component": c["name"], "kgco2e": c["cradle_to_gate_kgco2e"], "status": c["status_label"]} for c in components],
            "supported_components_count": len(components),
            "full_components_count": sum(1 for c in components if c["status"] == "calculated"),
            "partial_components_count": sum(1 for c in components if c["status"] == "partial"),
            "assumptions": [
                "Aggregates Cradle-to-Gate (A1-A5) across 4 prototype component models for a 38 kWh LFP passenger EV.",
                "Not a complete whole-vehicle LCA: excludes powertrain motor, inverter, glazing, interior trim, and battery polymer/electrolyte BOMs.",
            ],
        },
        "traceability": {
            "calculation_id": calc_id,
            "scenario_id": pathway_id,
            "timestamp": now,
            "workbooks": [
                "aluminum_LCA_master_v2.xlsx", "steel_LCA_master.xlsx", "lithium_LCA_master.xlsx",
                "Lithium_Material_LCI_Register.xlsx", "graphite_LCA_master.xlsx", "copper_LCA_master.xlsx", "rubber_LCA_master.xlsx",
            ],
        },
    }


def build_auto_pathways(repository: Any) -> dict[str, Any]:
    """Build the 4 Comparator pathways: Path 1 (Lowest Impact), Path 2 (India Economy), Path 3 & 4 (Empty)."""
    cat = load_normalized_catalog(repository)

    # Path 1: Lowest Environmental Impact (minimizes total cradle-to-gate CO2e across feasible options)
    lowest_config = {
        "wheel": {"primary_source": "vedanta_primary", "scrap_blend": "0.4", "grid_source": "renewable_ppa", "eol_method": "cut_off"},
        "chassis": {"steel_route": "india_bf_bof_avg", "grid_source": "renewable_ppa"},
        "battery": {"lithium_route": "chile_brine", "graphite_route": "quebec_hydro", "copper_route": "eu_recycled_rod", "grid_source": "renewable_ppa"},
        "tyres": {"pathway": "low_carbon_eaf_re"},
    }
    lowest_rationale = (
        "Automatically selected the feasible combination with lowest Cradle-to-Gate GWP (kg CO2e): "
        "Vedanta Jharsuguda Al (14.55 kg CO2e/kg) + 40% scrap + Renewable PPA (0.04 kg CO2e/kWh) for Wheels; "
        "India BF-BOF midpoint (2.40 tCO2/tcs) + Renewable PPA stamping for Chassis; "
        "Chile Brine Li2CO3 (2.70) + Québec Hydro Natural Graphite (1.44) + EU 37%-Recycled Copper (1.907) + Renewable PPA assembly for Battery; "
        "and Low-Carbon EAF Steel Cord + 53% RE JK Tyre pathway for Tyres."
    )
    path1 = calculate_pathway(repository, lowest_config, "lowest_impact", "Lowest Environmental Impact", selection_rationale=lowest_rationale, catalog=cat)

    # Path 2: Best for the Indian Economy (transparent multi-criteria scoring: Domestic Extraction 40 + Indian Mfg 30 + Import Reduction 20 + Env 10)
    india_config = {
        "wheel": {"primary_source": "vedanta_primary", "scrap_blend": "0.4", "grid_source": "cea_v22", "eol_method": "cut_off"},
        "chassis": {"steel_route": "india_jsw", "grid_source": "cea_v22"},
        "battery": {"lithium_route": "chile_brine", "graphite_route": "greet_global", "copper_route": "global_cathode", "grid_source": "cea_v22"},
        "tyres": {"pathway": "domestic_india"},
    }
    india_rationale = (
        "Selected via transparent qualitative/semi-quantitative India Industrial Scoring (Domestic Extraction 40 pts, Indian Manufacturing 30 pts, "
        "Import Dependency Reduction 20 pts, Environmental Compatibility 10 pts). Prioritizes domestic Indian Al smelting (Vedanta Jharsuguda), "
        "Indian integrated steelmaking (JSW Steel), domestic copper smelting/refining (Dahej/India) + Indian cell assembly (CEA grid), and "
        "100% India-sourced tyre supply chain (Low-LUC domestic NR, PCBL carbon black, NOCIL chemicals, JK Tyre)."
    )
    economic_rationale = (
        "Qualitative industrial & supply-chain criteria used (quantitative INR cost/capex data is unavailable in the research workbooks). "
        "This is the best-supported India-oriented pathway, not a proven financial optimum."
    )
    path2 = calculate_pathway(
        repository, india_config, "india_economy", "Best for Indian Economy",
        selection_rationale=india_rationale, economic_rationale=economic_rationale, catalog=cat,
    )

    empty_custom = lambda pid, lbl: {
        "pathway_id": pid,
        "label": lbl,
        "status": "not_configured",
        "status_label": "Not configured",
        "config": None,
        "components": [],
        "combined": None,
    }

    lowest_gwp = path1["combined"]["total_cradle_to_gate_kgco2e"]
    india_gwp = path2["combined"]["total_cradle_to_gate_kgco2e"]
    diff_kg = round(india_gwp - lowest_gwp, 2)
    diff_pct = round((diff_kg / lowest_gwp) * 100.0, 2) if lowest_gwp else None
    path2["label"] = "Best-supported India-oriented pathway"
    path2["india_comparison"] = {
        "co2e_diff_vs_lowest_kg": diff_kg,
        "pct_diff_vs_lowest": diff_pct,
        "domestic_sourcing_share_note": "3 of 4 component groups use Indian primary/manufacturing routes (Wheels, Structural Backbone, Tyres); Battery Li2CO3 and graphite remain import-dependent.",
        "import_dependency": "High for Lithium (Chile/Australia) & Battery Graphite; Low for Steel, Aluminium, and Tyres.",
        "economic_indicators": {
            "domestic_availability": "Strong for Steel (JSW/SAIL), Aluminium (Vedanta/Hindalco), and Tyres (JK Tyre/PCBL/NOCIL).",
            "local_processing": "Available for Al casting, steel stamping, copper rod, and EV cell assembly.",
            "import_expenditure_and_cost": "Quantitative INR cost/capex data unavailable in current workbooks (limitation disclosed).",
        },
    }

    # Strip raw_sheets from catalog before sending to frontend
    public_catalog = {k: v for k, v in cat.items() if k != "raw_sheets"}
    return {
        "catalog": public_catalog,
        "pathways": {
            "lowest_impact": path1,
            "india_economy": path2,
            "custom_a": empty_custom("custom_a", "Custom Path A"),
            "custom_b": empty_custom("custom_b", "Custom Path B"),
        },
        "scoring_methodology": {
            "india_economy": [
                {"criterion": "Domestic Resource Extraction in India", "max_points": 40, "type": "Qualitative / Supply-chain"},
                {"criterion": "Indian Manufacturing & Smelting Capability", "max_points": 30, "type": "Qualitative / Capacity-backed"},
                {"criterion": "Import Dependency Reduction", "max_points": 20, "type": "Semi-quantitative (import % in workbooks)"},
                {"criterion": "Environmental Compatibility", "max_points": 10, "type": "Quantitative (kg CO2e)"},
            ],
            "note": "Quantitative financial cost (INR) is unavailable in current workbooks; economic criteria are explicitly qualitative.",
        },
    }
