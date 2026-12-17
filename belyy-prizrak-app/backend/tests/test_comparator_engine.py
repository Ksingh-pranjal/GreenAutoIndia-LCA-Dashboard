# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import sys
from pathlib import Path

from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import main  # noqa: E402
from lca_engine import build_auto_pathways, calculate_pathway  # noqa: E402
from repositories import ExcelLcaRepository  # noqa: E402


def test_excel_repository_loads_and_reloads():
    repo = ExcelLcaRepository(BACKEND_DIR / "data")
    sheets = repo.get_all_sheets_for_material(["01_SCOPE", "08_EMISSION_FACTORS"], source_workbook="aluminum_LCA_master_v2.xlsx")
    assert len(sheets["01_SCOPE"]) > 0
    assert len(sheets["08_EMISSION_FACTORS"]) > 0
    repo.reload()
    assert repo._cache == {}


def test_auto_pathways_and_custom_empty_state():
    repo = ExcelLcaRepository(BACKEND_DIR / "data")
    comp = build_auto_pathways(repo)
    p1 = comp["pathways"]["lowest_impact"]
    p2 = comp["pathways"]["india_economy"]
    p3 = comp["pathways"]["custom_a"]
    p4 = comp["pathways"]["custom_b"]

    assert p1["status"] == "calculated"
    assert p2["status"] == "calculated"
    assert p3["status"] == "not_configured"
    assert p4["status"] == "not_configured"
    assert p1["combined"]["total_cradle_to_gate_kgco2e"] < p2["combined"]["total_cradle_to_gate_kgco2e"]
    assert "qualitative" in p2["economic_rationale"].lower()


def test_custom_pathway_calculation_and_unavailable_indicators():
    repo = ExcelLcaRepository(BACKEND_DIR / "data")
    cfg = {
        "wheel": {"primary_source": "hindalco_primary", "scrap_blend": "0", "grid_source": "cea_v22", "eol_method": "avoided_burden"},
        "chassis": {"steel_route": "asia_finished_coil", "grid_source": "cea_v22"},
        "battery": {"lithium_route": "au_cn_spodumene", "graphite_route": "china_sg", "copper_route": "global_cathode", "grid_source": "cea_v22"},
        "tyres": {"pathway": "import_high_luc"},
    }
    res = calculate_pathway(repo, cfg, "custom_a", "Custom Path A")
    assert len(res["components"]) == 4
    wheel = next(c for c in res["components"] if c["component_id"] == "wheel")
    assert wheel["module_d_kgco2e"] is not None and wheel["module_d_kgco2e"] < 0
    assert wheel["indicators"]["acidification"]["status"] == "Data unavailable"
    assert wheel["indicators"]["acidification"]["value"] is None
    assert res["traceability"]["calculation_id"].startswith("lca-")


def test_comparator_api_endpoints_and_reload():
    main.init_app_data()
    client = TestClient(main.app)

    r_comp = client.get("/api/comparator")
    assert r_comp.status_code == 200
    body = r_comp.json()
    assert "lowest_impact" in body["pathways"]
    assert body["pathways"]["custom_a"]["status"] == "not_configured"

    r_calc = client.post(
        "/api/comparator/calculate",
        json={
            "pathway_id": "custom_b",
            "label": "Custom Path B",
            "config": {
                "wheel": {"primary_source": "vedanta_primary", "scrap_blend": "0.2", "grid_source": "cea_v22", "eol_method": "cut_off"},
                "chassis": {"steel_route": "india_sail", "grid_source": "cea_v22"},
                "battery": {"lithium_route": "chile_brine", "graphite_route": "greet_global", "copper_route": "eu_recycled_rod", "grid_source": "cea_v22"},
                "tyres": {"pathway": "domestic_india"},
            },
        },
    )
    assert r_calc.status_code == 200
    assert r_calc.json()["pathway_id"] == "custom_b"
    assert r_calc.json()["combined"]["total_cradle_to_gate_kgco2e"] > 0

    r_reload = client.post("/api/data/reload")
    assert r_reload.status_code == 200
    assert r_reload.json()["materials_loaded"] == 7
