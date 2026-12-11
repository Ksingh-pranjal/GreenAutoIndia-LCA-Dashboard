# Belyy Prizrak — Automotive LCA Platform (MVP)

Five-page research prototype built with React + Vite and a FastAPI calculation/data API.

## Included
- **Overview Dashboard**:
  - Material-wise lifecycle emissions & stage-coverage matrix across all 7 datasets (`Steel`, `Aluminium (Wheel)`, `Copper`, `Graphite`, `Lithium`, `Rubber`, `Plastic`), keeping incompatible functional units (`kg CO₂e/kg` vs `kg CO₂e/wheel`) strictly separated.
  - Component-wise EV footprint comparing the completed **10.5 kg Cast Aluminium Alloy Wheel** (5 scenarios, `-53.60%` combined reduction from `267.37` to `124.05 kg CO₂e/wheel`) alongside transparent BOM-readiness statuses (`BOM required` / `Partial assessment`) for **EV Chassis**, **EV Battery Pack**, and **EV Tyres**.
  - Material-to-component relationship treemap & mapping without fabricated mass shares.
- **LCA Explorer**: Inspect all 7 workbooks with functional units, system boundaries, quality badges, Steel production routes (FY23-24) / candidate 4W EV grades / data gaps, and Aluminium Wheel 5-scenario & Cut-off vs Avoided-Burden EoL tables.
- **Calculation Engine**:
  - **Component LCA mode**: Interactive Aluminium Alloy Wheel calculator (`POST /api/calculate/wheel`) with scrap blend, producer EF, renewable electricity, and Cut-off vs Avoided-Burden EoL, plus transparent BOM-readiness checks for Chassis, Battery, and Tyres.
  - **Material Factor mode**: Per-kg factor × quantity (`POST /api/calculate`) with unit-compatibility validation.
- **Indian Industry Database**: Producer & facility directory enriched with Indian steel producers (`Tata Steel`, `JSW Steel`, `SAIL`, `AM/NS India`, EAF/EIF sectors) alongside Copper, Plastic, and Rubber references.
- **Report Updation Engine**: Upload queue with preview extraction and human-led review approval (`POST /api/reports/upload`, `POST /api/reports/{id}/approve`).
- First-entry declaration acknowledgement modal.

## Run locally (Windows)

### 1. Start API
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2. Start frontend in a second terminal
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173.

API health: http://localhost:8000/api/health

## Docker
```bash
docker compose up --build
```

## Important methodological limitations
- This is a presentation MVP, not a validated production LCA platform.
- Factor values are surfaced from the uploaded workbook sheets; system boundary, geography, verification status and data quality must be checked before formal use.
- The calculation API computes: raw material quantity × selected factor + optional electricity × grid factor + optional transport mass × distance × transport factor.
- It does not infer missing values, harmonise all material functional units, calculate full vehicle totals, or automatically reconcile competing datasets.
- Report upload stores files in `backend/data/review_queue` with preview extraction and human review status; core workbooks are never overwritten automatically.
- **Steel (`steel_LCA_master.xlsx`)**: Crude steel (`tcs`), corporate Scope 1+2, and finished coil (`tfs`) factors are kept strictly separate. 4W EV chassis BOM mass, grade-wise shares, stamping energy, and OEM transport distances remain unpopulated (`BOM required`).
- **Aluminium Wheel (`wheel_LCA_master_v2.xlsx`)**: Component-specific LCA for 1 cast A356.2 alloy wheel (`10.5 kg`). Cut-off and Avoided-Burden EoL approaches are kept separate, and Stage 4 Use Phase (`71.56` / `135.97 kg CO₂e`) is illustrative only and excluded from headline totals.
- The browser declaration acknowledgement is a user-interface gate, not legal certification.

## Stack
React, Vite, Recharts, Lucide React, FastAPI, Pydantic, OpenPyXL.
