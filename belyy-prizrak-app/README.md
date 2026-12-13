# Belyy Prizrak — India Automotive LCA Platform

A local research prototype with the original Belyy Prizrak React + Vite interface and FastAPI backend. This standalone package is based on the source project and uses the seven standardized material workbooks supplied in `elements.zip`.

## Run on Windows

1. Install **Python 3.10+** and **Node.js 20+**.
2. Extract this ZIP to a normal folder (avoid running it from inside the ZIP).
3. Double-click `START_WINDOWS.bat`.
4. Wait for both terminal windows to finish installing dependencies and starting.
5. Open `http://localhost:5173`. API health: `http://localhost:8000/api/health`.

The first run installs Python and frontend dependencies. Keep the two terminal windows open while using the app.

## Included workspace

- **Overview** — source-unit-compatible material factor comparison, four-rim aluminium A1–A5 stage breakdown, scenario comparison, component readiness, material/component links, and lifecycle-stage availability.
- **LCA Explorer** — all seven workbook datasets, emission-factor registry, quality labels, process/stage records, assumptions, gaps, and source references.
- **Calculation Engine** — interactive four-rim aluminium wheel/rim scenario calculator plus material-factor calculator. Mass-normalised factors only are accepted for direct mass calculations.
- **Indian Industry Database** — workbook-linked industry references and ecosystem directory entries.
- **Report Updation Engine** — upload queue, preview extraction, and manual review status. Uploaded documents do not automatically change master datasets.

## Dataset files

The `backend/data` folder contains:
- `steel_LCA_master.xlsx`
- `aluminum_LCA_master_v2.xlsx` (preferred newer aluminium workbook)
- `copper_LCA_master.xlsx`
- `graphite_LCA_master.xlsx`
- `lithium_LCA_master.xlsx`
- `plastic_LCA_master.xlsx`
- `rubber_LCA_master.xlsx`
- `Lithium_Material_LCI_Register.xlsx` (supporting register)
- `research/` supporting research notes
- Original Belyy Prizrak logo and generated insights index

The old legacy-schema workbooks were replaced by the supplied standardized master workbooks. The backend reads the standardized `01_SCOPE`–`16_RESULTS` structure, including the special Plastic header row.

## Important interpretation rules

- The aluminium workbook models **four A356.2 alloy wheel rims per MG Windsor EV reference vehicle**, with 10.5 kg per rim. This is not a generic per-wheel result.
- Aluminium workbook scenario calculations are independently evaluated from its input sheets because many workbook formula cells have blank cached results. Formula cells that depend on external sheet references are not trusted as cached numeric data.
- Aluminium A1–A5 and C1–C4 results are shown on their workbook basis. B1–B7 use-phase impact is explicitly CO₂-only and is kept separate from CO₂e results. Module D is reported separately and is not subtracted from the product footprint.
- Steel factors include CO₂-only and CO₂e values, crude-steel (tcs) and finished-coil (tfs) bases, and corporate Scope 1+2 indicators. These are not interchangeable or silently combined.
- Battery pack and tyre component totals remain blocked where verified BOM mass / chemistry / process inventory is missing. Material-level factors do not imply a complete component LCA.
- Missing data is shown as unavailable or as a data gap; it is never silently converted to zero.
- Assumption-based and proxy values retain their workbook classifications. The prototype is not an independently verified EPD or regulatory submission.

## Backend API

- `GET /api/health`
- `GET /api/materials`
- `GET /api/overview`
- `GET /api/components`
- `GET /api/insights`
- `GET /api/industry`
- `POST /api/calculate`
- `POST /api/calculate/wheel`
- `GET /api/reports`
- `POST /api/reports/upload`
- `POST /api/reports/{report_id}/approve`

## Project structure

- `backend/` — FastAPI service, workbook adapter, master datasets, report review queue.
- `frontend/` — React + Vite application and original visual components.
- `START_WINDOWS.bat` — one-click local startup for Windows.
- `docker-compose.yml` — optional container setup.

For local development, the backend can be started from `backend` with `uvicorn main:app --reload --port 8000`, and the frontend from `frontend` with `npm run dev`.
