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

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2. Start the website in a second terminal

```powershell
cd frontend
npm install
npm run dev
```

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

React, Vite, Recharts, Lucide React, FastAPI, Pydantic, OpenPyXL.
