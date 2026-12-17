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

import auth  # noqa: E402
import main  # noqa: E402


def test_initial_accounts_created_once_and_rbac_enforced(tmp_path, monkeypatch):
    # Isolate auth store to tmp_path so tests never pollute real credentials
    monkeypatch.setattr(auth, "LOCAL_USERS_FILE", tmp_path / "users.json")
    monkeypatch.setattr(auth, "LOCAL_AUDIT_FILE", tmp_path / "audit.json")
    monkeypatch.setattr(auth, "INITIAL_CREDS_FILE", tmp_path / "creds.txt")
    monkeypatch.setattr(auth, "SECRET_FILE", tmp_path / ".secret")
    monkeypatch.setattr(auth.user_store, "_use_mongo", lambda: False)

    init1 = auth.user_store.initialize_accounts_once()
    assert init1["created_count"] == 8
    init2 = auth.user_store.initialize_accounts_once()
    assert init2["created_count"] == 0
    assert init2["existing_count"] == 8

    # Parse generated temp passwords from creds file
    creds = {}
    for line in (tmp_path / "creds.txt").read_text(encoding="utf-8").splitlines():
        if "username:" in line and "temp_password:" in line:
            parts = [p.strip() for p in line.split("|")]
            uname = parts[1].split("username:")[1].strip()
            pw = parts[2].split("temp_password:")[1].strip()
            creds[uname] = pw

    main.init_app_data()
    client = TestClient(main.app)

    # Unauthenticated /api/reports -> 401
    assert client.get("/api/reports").status_code == 401

    # Login as Government
    r_gov = client.post("/api/auth/login", json={"username": "gov_india", "password": creds["gov_india"]})
    assert r_gov.status_code == 200
    gov_tok = r_gov.json()["access_token"]
    assert r_gov.json()["user"]["must_change_password"] is True

    # Government can upload a report to the pending review queue, but cannot approve it
    r_gov_up = client.post(
        "/api/reports/upload",
        headers={"Authorization": f"Bearer {gov_tok}"},
        files={"file": ("gov_note.txt", b"hello", "text/plain")},
    )
    assert r_gov_up.status_code == 200
    assert "PENDING" in r_gov_up.json()["status"]
    gov_report_id = r_gov_up.json()["id"]
    assert client.post(f"/api/reports/{gov_report_id}/approve", headers={"Authorization": f"Bearer {gov_tok}"}).status_code == 403
    gov_qfile = main.DATA / "review_queue" / gov_report_id
    if gov_qfile.exists():
        gov_qfile.unlink()

    # Login as Company and upload
    r_comp = client.post("/api/auth/login", json={"username": "company_tata_steel", "password": creds["company_tata_steel"]})
    comp_tok = r_comp.json()["access_token"]
    r_comp_up = client.post(
        "/api/reports/upload",
        headers={"Authorization": f"Bearer {comp_tok}"},
        files={"file": ("test_lca_note.txt", b"Sample LCA note", "text/plain")},
    )
    assert r_comp_up.status_code == 200
    report_id = r_comp_up.json()["id"]

    # Company cannot approve (403)
    assert client.post(f"/api/reports/{report_id}/approve", headers={"Authorization": f"Bearer {comp_tok}"}).status_code == 403

    # Login as Admin and approve
    r_adm = client.post("/api/auth/login", json={"username": "admin_1", "password": creds["admin_1"]})
    adm_tok = r_adm.json()["access_token"]
    r_app = client.post(f"/api/reports/{report_id}/approve", headers={"Authorization": f"Bearer {adm_tok}"})
    assert r_app.status_code == 200
    assert "APPROVED" in r_app.json()["status"]

    # Cleanup uploaded test file
    qfile = main.DATA / "review_queue" / report_id
    if qfile.exists():
        qfile.unlink()


def test_electricity_metadata_and_structural_backbone_and_timeline():
    main.init_app_data()
    client = TestClient(main.app)

    # Electricity metadata endpoint
    r_el = client.get("/api/electricity-metadata")
    assert r_el.status_code == 200
    assert r_el.json()["indian_grid_ef"]["value"] == 0.675

    # Material naming & Structural Backbone in overview
    r_ov = client.get("/api/overview")
    assert r_ov.status_code == 200
    ov = r_ov.json()
    comp_names = [c["name"] for c in ov["components"]]
    assert "EV Structural Backbone" in comp_names
    assert all("Partial" not in c["status"] for c in ov["components"])

    # EV Material Composition & Utilization (7 materials, no double-counting, actual workbook BOMs)
    mc = ov["material_composition"]
    assert mc["is_partial_bom"] is True
    assert len(mc["materials"]) == 7
    assert mc["total_accounted_mass_kg"] == 407.9

    # Evidence base summary (all 7 materials)
    assert len(ov["evidence_base"]) == 7

    # Research Gaps Register across all 7 materials + Structural Backbone
    r_ins = client.get("/api/insights")
    assert r_ins.status_code == 200
    rgr = r_ins.json()["research_gaps_register"]
    assert len(rgr["materials"]) == 7
    assert rgr["structural_backbone"]["component"] == "EV Structural Backbone"

    # Comparator timeline (10 stages with bullets) & India-oriented trade-offs
    r_cmp = client.get("/api/comparator")
    assert r_cmp.status_code == 200
    india_p = r_cmp.json()["pathways"]["india_economy"]
    assert india_p["label"] == "Best-supported India-oriented pathway"
    assert len(india_p["lifecycle_timeline"]) == 10
    assert len(india_p["lifecycle_timeline"][0]["bullets"]) >= 4
    assert "india_comparison" in india_p
