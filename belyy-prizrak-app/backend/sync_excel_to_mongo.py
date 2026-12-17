# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
from typing import Any

import openpyxl

from database import DatabaseUnavailableError, db_manager
from lca_data import ALL_SHEETS, SPECS, load_all_data, pick, quality_badge, to_float, val
from repositories import ExcelLcaRepository

BACKEND_DIR = Path(__file__).resolve().parent
DATA_DIR = BACKEND_DIR / "data"
TEMP_DIR = BACKEND_DIR.parent.parent / "temp_files"

MATERIAL_BY_WORKBOOK = {filename: name for name, filename, _ in SPECS}
MATERIAL_BY_WORKBOOK["Lithium_Material_LCI_Register.xlsx"] = "Lithium"


def _row_hash(row_data: dict[str, Any]) -> str:
    canonical = json.dumps(row_data, sort_keys=True, default=str)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def _extract_workbook_records(data_dir: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    repo = ExcelLcaRepository(data_dir)
    records: list[dict[str, Any]] = []
    stats = {
        "workbooks_inspected": 0,
        "worksheets_inspected": 0,
        "records_extracted": 0,
        "validation_failures": 0,
        "workbook_details": {},
    }
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    for path in sorted(data_dir.glob("*.xlsx")):
        stats["workbooks_inspected"] += 1
        wb_name = path.name
        material_code = MATERIAL_BY_WORKBOOK.get(wb_name, "Unknown")
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        sheet_names = list(wb.sheetnames)
        wb.close()
        stats["worksheets_inspected"] += len(sheet_names)
        wb_count = 0

        sheets = repo.get_all_sheets_for_material(sheet_names, source_workbook=wb_name)
        for sh_name, rows in sheets.items():
            for idx, row in enumerate(rows, start=1):
                clean_row = {k: v for k, v in row.items() if not str(k).startswith("_")}
                uid = pick(clean_row, "Unique ID", "Unique_ID", "Spec_ID", "EOL_ID", "Gap_ID", "Assumption_ID", "Source_ID")
                record_key = f"{wb_name}::{sh_name}::{uid or idx}"
                param_name = pick(clean_row, "Parameter name", "Parameter_Name", "Parameter Name", "Parameter", "Steel_Grade", "Route_Name")
                raw_val = pick(clean_row, "Value", "Share_Pct")
                quality_raw = pick(clean_row, "Data quality status", "Data_Quality_Status", "Approval_Status", default="")

                doc = {
                    "recordKey": record_key,
                    "uniqueId": str(uid) if uid is not None else f"{wb_name}:{sh_name}:{idx}",
                    "materialCode": material_code,
                    "sourceWorkbook": wb_name,
                    "sheetName": sh_name,
                    "rowIndex": idx,
                    "parameterName": str(param_name) if param_name is not None else None,
                    "numericValue": to_float(raw_val),
                    "unit": pick(clean_row, "Unit"),
                    "geography": pick(clean_row, "Geography"),
                    "referenceYear": pick(clean_row, "Data year", "Data_Year", "Reporting_Year"),
                    "source": pick(clean_row, "Source ID", "Source_ID"),
                    "sourceUrl": pick(clean_row, "Source URL/document", "Source_URL_or_Document", "Source URL / Document"),
                    "verificationStatus": quality_badge(quality_raw),
                    "dataQuality": str(quality_raw) if quality_raw else "Not stated",
                    "assumptions": pick(clean_row, "Description", "Assumptions"),
                    "limitations": pick(clean_row, "Limitations"),
                    "rowData": clean_row,
                    "rowHash": _row_hash(clean_row),
                    "version": 1,
                    "importedAt": now_iso,
                }
                records.append(doc)
                wb_count += 1
        stats["workbook_details"][wb_name] = {"sheets": len(sheet_names), "records": wb_count}

    stats["records_extracted"] = len(records)
    return records, stats


def _build_material_docs(data_dir: Path) -> list[dict[str, Any]]:
    repo = ExcelLcaRepository(data_dir)
    dataset = load_all_data(repo)
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    docs = []
    for m in dataset["materials"]:
        docs.append({
            "materialCode": m["name"],
            "displayName": "Aluminium" if m["name"] == "Aluminium (Wheel)" else m["name"],
            "sourceWorkbook": m["file"],
            "recordCount": m["record_count"],
            "factorCount": len(m.get("factors", [])),
            "metadata": m.get("metadata", {}),
            "updatedAt": now_iso,
        })
    return docs


def synchronize(apply_changes: bool = True, force_verified: bool = False) -> dict[str, Any]:
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    records, stats = _extract_workbook_records(DATA_DIR)
    material_docs = _build_material_docs(DATA_DIR)
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    report: dict[str, Any] = {
        "timestamp": now_iso,
        "mode": "apply" if apply_changes else "dry_run",
        "mongodb_connected": False,
        "backup_file": None,
        "workbooks_inspected": stats["workbooks_inspected"],
        "worksheets_inspected": stats["worksheets_inspected"],
        "records_extracted": stats["records_extracted"],
        "records_imported": 0,
        "records_updated": 0,
        "records_unchanged": 0,
        "conflicting_records": 0,
        "missing_from_excel": 0,
        "validation_failures": stats["validation_failures"],
        "collections_affected": [],
        "workbook_details": stats["workbook_details"],
        "error": None,
    }

    try:
        db_manager.ping()
        report["mongodb_connected"] = True
    except DatabaseUnavailableError as exc:
        report["error"] = str(exc)
        out_path = TEMP_DIR / "excel_mongo_sync_report.json"
        out_path.write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")
        return report

    # Connected to MongoDB: create backup first
    existing_records = list(db_manager.lca_records.find({}))
    existing_materials = list(db_manager.materials.find({}))
    backup_path = TEMP_DIR / f"mongo_backup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    backup_path.write_text(
        json.dumps({"lca_records": existing_records, "materials": existing_materials}, indent=2, default=str),
        encoding="utf-8",
    )
    report["backup_file"] = str(backup_path)

    existing_by_key = {d.get("recordKey"): d for d in existing_records if d.get("recordKey")}
    excel_keys = {d["recordKey"] for d in records}
    report["missing_from_excel"] = sum(1 for k in existing_by_key if k not in excel_keys)

    for doc in records:
        key = doc["recordKey"]
        prev = existing_by_key.get(key)
        if prev is None:
            report["records_imported"] += 1
            if apply_changes:
                db_manager.lca_records.update_one({"recordKey": key}, {"$set": doc}, upsert=True)
        elif prev.get("manuallyVerified") and not force_verified and prev.get("rowHash") != doc["rowHash"]:
            report["conflicting_records"] += 1
        elif prev.get("rowHash") == doc["rowHash"]:
            report["records_unchanged"] += 1
        else:
            report["records_updated"] += 1
            if apply_changes:
                doc["version"] = int(prev.get("version", 1)) + 1
                db_manager.lca_records.update_one({"recordKey": key}, {"$set": doc}, upsert=True)

    if apply_changes:
        for mdoc in material_docs:
            db_manager.materials.update_one({"materialCode": mdoc["materialCode"]}, {"$set": mdoc}, upsert=True)
        db_manager.import_history.insert_one({
            "timestamp": now_iso,
            "workbooksInspected": report["workbooks_inspected"],
            "recordsImported": report["records_imported"],
            "recordsUpdated": report["records_updated"],
            "recordsUnchanged": report["records_unchanged"],
            "conflictingRecords": report["conflicting_records"],
            "backupFile": report["backup_file"],
        })
        report["collections_affected"] = ["lca_records", "materials", "import_history"]

    out_path = TEMP_DIR / "excel_mongo_sync_report.json"
    out_path.write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Synchronize Excel LCA workbooks to MongoDB Atlas.")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing to MongoDB.")
    parser.add_argument("--force-verified", action="store_true", help="Overwrite manually verified records on conflict.")
    args = parser.parse_args()
    res = synchronize(apply_changes=not args.dry_run, force_verified=args.force_verified)
    print(json.dumps(res, indent=2, default=str))
