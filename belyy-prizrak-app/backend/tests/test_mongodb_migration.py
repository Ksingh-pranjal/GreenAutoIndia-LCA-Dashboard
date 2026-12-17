# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import datetime
import sys
from pathlib import Path

from bson import Decimal128, ObjectId
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import main  # noqa: E402
from database import DatabaseUnavailableError, MongoManager  # noqa: E402
from lca_data import load_all_data  # noqa: E402
from repositories.lca_repository import LcaRepository, bson_to_json_safe  # noqa: E402


class FakeCursor:
    def __init__(self, docs):
        self._docs = list(docs)

    def sort(self, keys):
        for key, direction in reversed(keys):
            self._docs.sort(key=lambda d: str(d.get(key, "")), reverse=(direction < 0))
        return self

    def __iter__(self):
        return iter(self._docs)


class FakeCollection:
    def __init__(self, docs):
        self._docs = docs

    def find(self, query):
        matched = []
        for doc in self._docs:
            if all(doc.get(k) == v for k, v in query.items()):
                matched.append(doc)
        return FakeCursor(matched)


def _sample_docs():
    return [
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "01_SCOPE",
            "rowIndex": 1,
            "recordKey": "al_scope_1",
            "rowData": {
                "Parameter name": "Functional unit",
                "Value": "4 cast A356.2 alloy wheel rims per MG Windsor EV reference vehicle; 10.5 kg/rim",
            },
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "02_SPECIFICATION",
            "rowIndex": 1,
            "recordKey": "al_spec_1",
            "rowData": {"Parameter name": "Mass per rim", "Value": 10.5},
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "02_SPECIFICATION",
            "rowIndex": 2,
            "recordKey": "al_spec_2",
            "rowData": {"Parameter name": "Wheel rim quantity", "Value": 4},
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "05_RAW_MATERIAL_LCI",
            "rowIndex": 1,
            "recordKey": "al_raw_1",
            "rowData": {"Parameter name": "Hindalco Primary Aluminium", "Value": Decimal128("17.06")},
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "05_RAW_MATERIAL_LCI",
            "rowIndex": 2,
            "recordKey": "al_raw_2",
            "rowData": {"Parameter name": "Secondary Recycled Al Ingot", "Value": 0.5},
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "08_EMISSION_FACTORS",
            "rowIndex": 1,
            "recordKey": "al_ef_1",
            "rowData": {
                "Parameter name": "Hindalco Primary Aluminium EF",
                "Value": 17.06,
                "Unit": "kg CO2e/kg",
                "Geography": "India",
                "Data year": 2024,
                "Data quality status": "VERIFIED_PRIMARY",
            },
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "10_RECYCLING_EOL",
            "rowIndex": 1,
            "recordKey": "al_eol_1",
            "rowData": {"Parameter name": "Collection / Recovery Rate", "Value": 0.9},
        },
        {
            "_id": ObjectId(),
            "materialCode": "ALUMINIUM",
            "sourceWorkbook": "aluminum_LCA_master_v2.xlsx",
            "sheetName": "10_RECYCLING_EOL",
            "rowIndex": 2,
            "recordKey": "al_eol_2",
            "rowData": {"Parameter name": "Remelt Yield", "Value": 0.92},
        },
        # Duplicate uniqueId test in Rubber
        {
            "_id": ObjectId(),
            "materialCode": "RUBBER",
            "sourceWorkbook": "rubber_LCA_master.xlsx",
            "sheetName": "08_EMISSION_FACTORS",
            "rowIndex": 1,
            "recordKey": "rub_ef_1",
            "uniqueId": "DUP-01",
            "rowData": {
                "Parameter name": "Natural Rubber",
                "Value": 1.8,
                "Unit": "kg CO2e/kg",
            },
        },
        {
            "_id": ObjectId(),
            "materialCode": "RUBBER",
            "sourceWorkbook": "rubber_LCA_master.xlsx",
            "sheetName": "08_EMISSION_FACTORS",
            "rowIndex": 2,
            "recordKey": "rub_ef_2",
            "uniqueId": "DUP-01",
            "rowData": {
                "Parameter name": "Synthetic Rubber",
                "Value": 2.9,
                "Unit": "kg CO2e/kg",
            },
        },
    ]


def test_bson_to_json_safe():
    oid = ObjectId()
    dt = datetime.datetime(2026, 12, 13, 12, 0, tzinfo=datetime.timezone.utc)
    out = bson_to_json_safe({"id": oid, "dec": Decimal128("12.34"), "dt": dt})
    assert out["id"] == str(oid)
    assert out["dec"] == 12.34
    assert out["dt"] == dt.isoformat()


def test_repository_preserves_duplicate_unique_ids():
    repo = LcaRepository(FakeCollection(_sample_docs()))
    rows = repo.get_sheet_rows("08_EMISSION_FACTORS", source_workbook="rubber_LCA_master.xlsx")
    assert len(rows) == 2
    assert rows[0]["_recordKey"] == "rub_ef_1"
    assert rows[1]["_recordKey"] == "rub_ef_2"
    assert rows[0]["Parameter name"] == "Natural Rubber"
    assert rows[1]["Parameter name"] == "Synthetic Rubber"


def test_load_all_data_from_repository():
    repo = LcaRepository(FakeCollection(_sample_docs()))
    dataset = load_all_data(repo)
    names = [m["name"] for m in dataset["materials"]]
    assert "Aluminium" in names
    assert "Rubber" in names
    assert dataset["wheel"] is not None


def test_database_unavailable_raises_without_uri():
    mgr = MongoManager(uri="", db_name="green_auto_lca")
    try:
        mgr.ping()
        assert False, "Expected DatabaseUnavailableError"
    except DatabaseUnavailableError:
        pass


def test_api_routes_and_wheel_calculation():
    repo = LcaRepository(FakeCollection(_sample_docs()))
    main.init_app_data(repository=repo)
    client = TestClient(main.app)

    r_health = client.get("/api/health")
    assert r_health.status_code == 200
    assert r_health.json()["database"] == "connected"

    r_mat = client.get("/api/materials")
    assert r_mat.status_code == 200
    assert len(r_mat.json()) == 2

    r_wheel_cut = client.post(
        "/api/calculate/wheel",
        json={"scrap_blend": 0.4, "primary_ef_kg_per_kg": 17.06, "grid_ef_kg_per_kwh": 0.04, "eol_method": "cut_off"},
    )
    assert r_wheel_cut.status_code == 200
    data_cut = r_wheel_cut.json()
    assert data_cut["stages"]["module_d_separate_kgco2e"] is None
    assert data_cut["reduction_vs_baseline_pct"] > 0

    r_wheel_ab = client.post(
        "/api/calculate/wheel",
        json={"scrap_blend": 0.4, "primary_ef_kg_per_kg": 17.06, "grid_ef_kg_per_kwh": 0.04, "eol_method": "avoided_burden"},
    )
    assert r_wheel_ab.status_code == 200
    assert r_wheel_ab.json()["stages"]["module_d_separate_kgco2e"] < 0

    r_wheel_bad = client.post(
        "/api/calculate/wheel",
        json={"scrap_blend": 0.0, "primary_ef_kg_per_kg": 17.06, "grid_ef_kg_per_kwh": 0.675, "eol_method": "invalid"},
    )
    assert r_wheel_bad.status_code == 400
