<<<<<<< HEAD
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
=======
# Belyy Prizrak — India Automotive LCA Insights Platform

A five-page React + Vite frontend with a FastAPI backend for the Green Auto India Challenge 2 presentation prototype.

## What changed in this version

- **Overview:** visual GWP pathway comparisons by material, tyre composition-range bars, dataset coverage cards, and explicit unavailable-data panels for lifecycle-stage and vehicle/component contribution views.
- **LCA Explorer:** material tabs, source-reported GWP pathway charts, functional-unit and boundary labels, lifecycle inventory flow cards, and explicit proxy / scenario / missing-data labels. Raw workbook tables are no longer the primary user-facing experience.
- **Calculation Engine:** retained from the earlier working version.
- **Indian Industry Database:** material-wise producer and supply-chain cards plus capacity/scale charts where numeric values are available. Market share is never fabricated from company capacity or presence.
- **Report Updation Engine:** retained. Uploaded documents are stored in a review queue and previewed; a review action does not silently change the core datasets.

## Data included

- Copper, Graphite, Lithium, Plastic and Rubber Excel workbooks.
- Steel chassis-backbone research report (Markdown). There is not yet a structured steel workbook.
- `backend/data/insights.json` is the presentation-oriented extraction generated from those supplied sources. The original workbooks remain included as the source of truth.

## Run locally on Windows

### 1. Start the API

>>>>>>> 17d00bc22e0eeefd672e44d89012c59f7a24c35f
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

<<<<<<< HEAD
### 2. Start frontend in a second terminal
=======
### 2. Start the website in a second terminal

>>>>>>> 17d00bc22e0eeefd672e44d89012c59f7a24c35f
```powershell
cd frontend
npm install
npm run dev
```
<<<<<<< HEAD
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
=======

Open http://localhost:5173. API health: http://localhost:8000/api/health. API documentation: http://localhost:8000/docs.

You can also run `START_WINDOWS.bat` from the project root after Node.js and Python are installed.

## Data interpretation rules

- Values are shown using the functional unit, geography, system boundary, reporting period and data classification supplied in the research.
- `PROXY_NON_INDIAN` means an international proxy, not India-specific primary data.
- Scenario values remain labelled as scenarios; they are not presented as observed national averages.
- Missing / `UNAVAILABLE` values are shown as not found or as data gaps, never as zero.
- Per-kg pathway factors with different system boundaries are shown within their material context and are not summed into a vehicle footprint.
- Tyre composition values are independent typical PCR ranges. Because some entries overlap or group materials (for example carbon black + silica), the visualization uses bars rather than a 100% pie chart.
- Company capacity, national category production and company presence are not relabelled as market share. A market-share chart requires comparable company-level numerator and same-period market denominator data.
- Vehicle/component contribution and complete lifecycle-stage emission contributions remain unavailable wherever component BOM, mass allocation or stage-level GWP data are not present.

## Stack

>>>>>>> 17d00bc22e0eeefd672e44d89012c59f7a24c35f
React, Vite, Recharts, Lucide React, FastAPI, Pydantic, OpenPyXL.
