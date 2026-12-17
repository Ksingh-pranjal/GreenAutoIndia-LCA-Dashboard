# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

import openpyxl
from bson import Decimal128, ObjectId


def bson_to_json_safe(value: Any) -> Any:
    """Recursively convert BSON/Python types into JSON-serializable values."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, ObjectId):
        return str(value)
    if isinstance(value, Decimal128):
        return float(value.to_decimal())
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, (datetime.datetime, datetime.date)):
        return value.isoformat()
    if isinstance(value, dict):
        return {str(k): bson_to_json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [bson_to_json_safe(v) for v in value]
    return str(value)


class LcaRepository:
    """Repository/data adapter for querying LCA records from MongoDB."""

    def __init__(self, lca_records_collection: Any, materials_collection: Any = None) -> None:
        self._lca_records = lca_records_collection
        self._materials = materials_collection

    @staticmethod
    def _build_query(
        material_code: str | None = None,
        source_workbook: str | None = None,
        sheet_name: str | None = None,
    ) -> dict[str, Any]:
        query: dict[str, Any] = {}
        if material_code:
            query["materialCode"] = material_code
        if source_workbook:
            query["sourceWorkbook"] = source_workbook
        if sheet_name:
            query["sheetName"] = sheet_name
        return query

    @staticmethod
    def _reconstruct_row(doc: dict[str, Any]) -> dict[str, Any]:
        raw_row = doc.get("rowData")
        row: dict[str, Any] = bson_to_json_safe(raw_row) if isinstance(raw_row, dict) else {}
        if "recordKey" in doc and doc["recordKey"] is not None:
            row.setdefault("_recordKey", bson_to_json_safe(doc["recordKey"]))
        if "uniqueId" in doc and doc["uniqueId"] is not None:
            row.setdefault("_uniqueId", bson_to_json_safe(doc["uniqueId"]))
        if "sourceWorkbook" in doc and doc["sourceWorkbook"] is not None:
            row.setdefault("_sourceWorkbook", bson_to_json_safe(doc["sourceWorkbook"]))
        if "sheetName" in doc and doc["sheetName"] is not None:
            row.setdefault("_sheetName", bson_to_json_safe(doc["sheetName"]))
        if "_id" in doc and doc["_id"] is not None:
            row.setdefault("_id", bson_to_json_safe(doc["_id"]))
        return row

    def get_material_records(
        self,
        material_code: str | None = None,
        source_workbook: str | None = None,
        sheet_name: str | None = None,
    ) -> list[dict[str, Any]]:
        query = self._build_query(
            material_code=material_code,
            source_workbook=source_workbook,
            sheet_name=sheet_name,
        )
        cursor = self._lca_records.find(query)
        if hasattr(cursor, "sort"):
            cursor = cursor.sort([("sheetName", 1), ("rowIndex", 1), ("recordKey", 1), ("_id", 1)])
        return [bson_to_json_safe(doc) for doc in cursor]

    def get_sheet_rows(
        self,
        sheet_name: str,
        material_code: str | None = None,
        source_workbook: str | None = None,
    ) -> list[dict[str, Any]]:
        docs = self.get_material_records(
            material_code=material_code,
            source_workbook=source_workbook,
            sheet_name=sheet_name,
        )
        return [self._reconstruct_row(doc) for doc in docs]

    def get_all_sheets_for_material(
        self,
        sheet_names: list[str],
        material_code: str | None = None,
        source_workbook: str | None = None,
    ) -> dict[str, list[dict[str, Any]]]:
        """Fetch all sheets for a material in a single query and group by sheetName."""
        docs = self.get_material_records(
            material_code=material_code,
            source_workbook=source_workbook,
        )
        grouped: dict[str, list[dict[str, Any]]] = {s: [] for s in sheet_names}
        for doc in docs:
            sh = doc.get("sheetName")
            if sh in grouped:
                grouped[sh].append(self._reconstruct_row(doc))
        return grouped


class ExcelLcaRepository:
    """Fallback repository that reads LCA sheets directly from local Excel workbooks."""

    def __init__(self, data_dir: Path | str) -> None:
        self._data_dir = Path(data_dir)
        self._cache: dict[str, dict[str, list[dict[str, Any]]]] = {}

    def reload(self) -> None:
        """Clear cached workbooks so updated Excel files are re-read on next access."""
        self._cache.clear()

    def _load_workbook(self, source_workbook: str) -> dict[str, list[dict[str, Any]]]:
        if source_workbook in self._cache:
            return self._cache[source_workbook]
        path = self._data_dir / source_workbook
        sheets: dict[str, list[dict[str, Any]]] = {}
        if not path.exists():
            self._cache[source_workbook] = sheets
            return sheets
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        try:
            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                rows_iter = ws.iter_rows(values_only=True)
                header_row = next(rows_iter, None)
                if not header_row:
                    sheets[sheet_name] = []
                    continue
                headers = [
                    str(h).strip() if h is not None and str(h).strip() else f"col_{idx}"
                    for idx, h in enumerate(header_row)
                ]
                parsed: list[dict[str, Any]] = []
                for raw_row in rows_iter:
                    if not any(cell is not None and str(cell).strip() != "" for cell in raw_row):
                        continue
                    row_dict = {
                        headers[idx]: bson_to_json_safe(raw_row[idx] if idx < len(raw_row) else None)
                        for idx in range(len(headers))
                    }
                    parsed.append(row_dict)
                sheets[sheet_name] = parsed
        finally:
            wb.close()
        self._cache[source_workbook] = sheets
        return sheets

    def get_all_sheets_for_material(
        self,
        sheet_names: list[str],
        material_code: str | None = None,
        source_workbook: str | None = None,
    ) -> dict[str, list[dict[str, Any]]]:
        if not source_workbook:
            return {s: [] for s in sheet_names}
        wb_sheets = self._load_workbook(source_workbook)
        return {s: list(wb_sheets.get(s, [])) for s in sheet_names}
