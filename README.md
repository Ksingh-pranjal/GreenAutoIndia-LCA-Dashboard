# Green Auto India — India-Specific Automotive LCA Database & Decision-Support Platform

[![Live Demo](https://img.shields.io/badge/Live%20Application-http%3A%2F%2F84.12.143.73%2F-1E1E2C?style=for-the-badge)](http://84.12.143.73/)

---

## A. Project Identity

- **Project Name:** Green Auto India
- **Team Name:** Belyy Prizrak
- **Team ID:** `TM-1BCF394C942`
- **Hackathon Challenge:** Challenge 2 — Creation of an India-Specific Life Cycle Assessment (LCA) Database for the Automotive Sector
- **Description:** A transparent, traceable, and calculation-ready India-specific automotive LCA database and decision-support web platform built around a provisional 4-wheel electric passenger vehicle prototype.

---

## B. Live Application

- **Live Deployed URL:** **[http://84.12.143.73/](http://84.12.143.73/)**

---

## C. Problem Statement

Conventional Life Cycle Assessment (LCA) workflows in the Indian automotive sector frequently rely on global or European background databases that do not reflect Indian electricity grid mixes, domestic metallurgical/manufacturing routes, Indian freight corridors, or local supply-chain realities. Furthermore, generic carbon calculators often conceal system boundaries, mix CO₂-only and CO₂e gas bases, treat missing inventory data as zero, and hide international proxy substitutions.

**Green Auto India** addresses this gap by organizing India-specific material, process, transport, and end-of-life data into a standardized, source-traceable LCA database and decision-support platform that keeps boundaries, data quality classifications, proxies, and research gaps explicit.

---

## D. Our Solution

The platform implements six integrated workspaces backed by standardized research workbooks (`01_SCOPE`–`16_RESULTS`):

1. **Overview Dashboard**
   - Source-unit-compatible material emission-factor benchmarks.
   - Four-rim Aluminium Alloy Wheel A1–A5 breakdown and scenario comparison.
   - 7-Material Element Wheel showing research record coverage across all seven material categories (**Aluminium, Steel, Lithium, Graphite, Rubber, Copper, Plastic**).
   - **EV Material Composition & Utilization** visualization (horizontal stacked bar and mass/share table built strictly from prototype BOM records without double-counting).
   - **Connected Evidence Base** table summarizing available factors, lifecycle stages, Indian primary vs. international proxy counts, and component verification status.
2. **LCA Explorer**
   - Material-by-material inspection across all seven research workbooks with unit-grouped GWP charts, explanatory chart subtitles, quality badges (`Source verified`, `Verified secondary`, `Proxy`, `Estimated / scenario`, `Workbook-derived`, `Missing`), lifecycle inventory records, and Steel / Aluminium Alloy Wheel detail views.
   - **7-Material Research Gaps Register** (plus a dedicated **Structural Backbone** sub-register) documenting original gaps, resolutions, supporting sources, data classifications, statuses, and remaining limitations.
3. **Comparator**
   - Compares four prototype pathways side by side: **Lowest Environmental Impact**, **Best-supported India-oriented pathway** (multi-criteria supply-chain scoring with explicit CO₂e trade-offs and economic limitations), **Custom Path A**, and **Custom Path B**.
   - **Preview Pathway** modal presenting a 10-stage chronological lifecycle timeline (`A1` through `C1–C4` and separate `Module D`) with concise bullet points showing exact engine/user selections, emission factors, sources, assumptions, and missing-data disclosures.
4. **Calculation Engine**
   - Per-kg material factor calculator accepting only mass-normalised emission factors, with automatic electricity emission-factor selection (verified manufacturer/facility factor → documented Indian grid average `0.675 kg CO2/kWh`, CEA v22.0) and automatic `kWh/kg` extraction where present in `06_PROCESSING_LCI`.
   - Interactive **Indian Grid Emission Factor** information tooltip documenting value, unit, reference year, source, geographic scope, and methodology.
5. **Indian Industry Database**
   - Producer, facility, capacity, and supply-chain reference view extracted from `04_SUPPLY_CHAIN` records alongside dataset-linked Indian ecosystem references.
6. **Report Updation Engine (RBAC-Protected)**
   - Database-backed authentication (`Government`, `Company`, `Academic Researcher`, `Administrator`) with PBKDF2-SHA256 salted password hashes, signed HMAC-SHA256 tokens, mandatory first-login password change, and audit logging.
   - Authenticated users can upload supporting documents (`PDF`, `DOCX`, `XLSX`, `XLS`, `CSV`, `TXT`, `MD`) with preview extraction into a human review queue; **only Administrators** can approve or reject submissions before manual dataset integration.

---

## E. Technology Stack

- **Frontend:** React `^18.3.1`, Vite `^6.0.7`, TypeScript `~5.7.2` (toolchain), Recharts `^2.15.0`, Lucide React `^0.468.0`
- **Backend:** Python (`3.10+` / `3.12` in Docker), FastAPI `0.115.6`, Uvicorn `0.34.0`, Pydantic `>=2.10.4`
- **Database:** MongoDB Atlas via PyMongo `4.11.3` + `certifi` (with automatic local Excel workbook fallback via `ExcelLcaRepository` when MongoDB is unreachable)
- **Data & Document Processing:** `openpyxl` `3.1.5`, `PyMuPDF` `1.25.1`, `python-docx` `1.1.2`, `python-dotenv` `1.0.1`, `python-multipart` `0.0.20`
- **Testing:** `pytest` `8.3.5` (with FastAPI `TestClient`)
- **Infrastructure & Deployment:** Docker & Docker Compose (`belyy-prizrak-app/docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`), Windows launcher (`START_WINDOWS.bat`)

---

## F. Project Architecture

```mermaid
flowchart LR
    User["Browser User"] --> FE["React + Vite Frontend\n(Overview, Explorer, Comparator, Calculator, Industry, Reports)"]
    FE -->|"REST JSON + Bearer Token"| API["FastAPI Backend\n(main.py, auth.py, lca_data.py, lca_engine.py)"]
    API -->|"Primary Data Adapter (LcaRepository)"| Mongo[("MongoDB Atlas\ngreen_auto_lca")]
    API -->|"Automatic Fallback (ExcelLcaRepository)"| Excel[("Master Workbooks\nbackend/data/*.xlsx")]
    API -->|"RBAC Review Queue"| Queue[("Local Review Queue\nbackend/data/review_queue/")]
```

- On startup (`lifespan` in `belyy-prizrak-app/backend/main.py`), the FastAPI backend pings MongoDB Atlas (`database.py`) and loads the standardized `01_SCOPE`–`16_RESULTS` sheets via `LcaRepository`. If MongoDB is unreachable, it transparently falls back to `ExcelLcaRepository` reading `belyy-prizrak-app/backend/data/*.xlsx`.
- `belyy-prizrak-app/backend/sync_excel_to_mongo.py` provides repeatable backup, diff comparison, and upsert synchronization from the Excel workbooks to MongoDB (`lca_records`, `materials`, `import_history`).

---

## G. Database Setup and Provided Dataset

> **IMPORTANT – DATABASE AND DATASET ACCESS**
>
> The database dataset, supporting database files, and associated data required for reproducing the project have been submitted separately as a ZIP archive to the hackathon organizers.
>
> If you are evaluating this repository and need to connect to the database or restore the original dataset, please refer to the separately submitted ZIP file.
>
> The ZIP archive should be used as the reference for obtaining the database-related files and dataset.

### Database Configuration
1. Copy `belyy-prizrak-app/backend/.env.example` to `belyy-prizrak-app/backend/.env`.
2. Set `MONGODB_URI`, `MONGODB_DATABASE` (default: `green_auto_lca`), and optionally `AUTH_SECRET` in `.env`.
3. To inspect or synchronize the Excel workbooks into MongoDB Atlas (after creating an automatic JSON backup in `temp_files/`):
   ```bash
   cd belyy-prizrak-app/backend
   python sync_excel_to_mongo.py --dry-run
   python sync_excel_to_mongo.py
   ```
4. If MongoDB Atlas is not configured or unreachable during local evaluation, the backend automatically falls back to `ExcelLcaRepository` using the workbooks in `belyy-prizrak-app/backend/data/`.

---

## H. Running the Project Locally

### 1. Prerequisites
- **Python 3.10+** (Docker uses `python:3.12-slim`)
- **Node.js 20+** and **npm**
- **Git**

### 2. Clone the Repository
```bash
git clone https://github.com/Ksingh-pranjal/GreenAutoIndia-LCA-Dashboard.git
cd GreenAutoIndia-LCA-Dashboard
```

### 3. Configure Environment Variables
Create `belyy-prizrak-app/backend/.env` from `belyy-prizrak-app/backend/.env.example` (see Section J).

### 4. Backend Setup & Startup (Terminal 1)
```bash
cd belyy-prizrak-app/backend
python -m venv .venv
# On Windows PowerShell: .venv\Scripts\Activate.ps1
# On macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
- Verify backend health at: `http://localhost:8000/api/health`

### 5. Frontend Setup & Startup (Terminal 2)
```bash
cd belyy-prizrak-app/frontend
npm install
npm run dev
```
- Access the local application at: `http://localhost:5173`
- *(Optional)* Set `VITE_API_URL=http://localhost:8000` if running the backend on a custom host/port.

### 6. Running Automated Tests & Production Build
- **Backend Tests** (from `belyy-prizrak-app/backend`):
  ```bash
  pytest -q
  ```
- **Frontend Production Build** (from `belyy-prizrak-app/frontend`):
  ```bash
  npm run build
  ```

### 7. Optional One-Click Windows / Docker Startup
- **Windows:** Run `belyy-prizrak-app/START_WINDOWS.bat`
- **Docker Compose:** From `belyy-prizrak-app/`, run `docker compose up --build`

---

## I. Project Directory Structure

```text
GreenAutoIndia-LCA-Dashboard/
├── .gitignore
├── README.md
├── data/                                   # Reference copies of 7 master LCA workbooks, LCI register & research reports
└── belyy-prizrak-app/
    ├── README.md                           # App-level setup & LCA interpretation notes
    ├── DATASET_INTEGRATION_NOTES.md        # Workbook adapter & boundary rules
    ├── START_WINDOWS.bat                   # Windows local launcher
    ├── docker-compose.yml                  # Container setup (api + web)
    ├── backend/
    │   ├── .env.example                    # Placeholder environment template
    │   ├── Dockerfile
    │   ├── requirements.txt
    │   ├── main.py                         # FastAPI application & endpoints
    │   ├── auth.py                         # Database-backed auth, RBAC & audit logging
    │   ├── database.py                     # MongoDB Atlas connection manager
    │   ├── lca_data.py                     # Workbook loader, composition, evidence base, gaps & auto electricity
    │   ├── lca_engine.py                   # Comparator engine & 10-stage lifecycle timeline
    │   ├── sync_excel_to_mongo.py          # Excel-to-MongoDB synchronization tool
    │   ├── repositories/
    │   │   ├── __init__.py
    │   │   └── lca_repository.py           # MongoDB & Excel repository adapters
    │   ├── tests/
    │   │   ├── test_mongodb_migration.py
    │   │   ├── test_comparator_engine.py
    │   │   └── test_alignment_and_auth.py
    │   └── data/                           # Master Excel workbooks & supporting research Markdown reports
    └── frontend/
        ├── Dockerfile
        ├── index.html
        ├── package.json
        ├── public/logo.png
        └── src/
            ├── main.jsx                    # Application shell & pages
            ├── style.css                   # Application styling & UI refinement layer
            └── components/
                ├── OverviewSection.jsx     # Overview charts & EV Material Composition
                ├── ExplorerExtras.jsx      # Steel/Wheel details & 7-material Research Gaps Register
                ├── ComparatorPage.jsx      # Pathway comparison & Preview Pathway timeline modal
                ├── WheelCalculator.jsx     # Component calculator module
                └── UiHelpers.jsx           # ErrorBoundary & DismissibleModal
```

---

## J. Configuration and Environment Variables

Refer to `belyy-prizrak-app/backend/.env.example`:

| Variable | Description | Example Placeholder |
| :--- | :--- | :--- |
| `MONGODB_URI` | MongoDB Atlas connection string | `mongodb+srv://<username>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority` |
| `MONGODB_DATABASE` | Target MongoDB database name | `green_auto_lca` |
| `AUTH_SECRET` | Secret key for HMAC-SHA256 session tokens | `<replace-with-random-hex-secret>` |
| `VITE_API_URL` | Frontend API base URL (optional, defaults to `http://localhost:8000`) | `http://localhost:8000` |

Never commit `.env` files, database passwords, or generated credentials to version control.

---

## K. Important Notes and Limitations

- **Provisional Vehicle & Component Scope:** The four-wheel passenger EV scope (`38 kWh LFP` battery pack, `220 kg` Structural Backbone, `4 × 10.5 kg` A356.2 Aluminium Alloy Wheel rims, `4 × 11.0 kg` tyres) uses engineering assumptions and scenario BOMs where verified OEM teardowns are pending.
- **Partial Prototype Material Composition:** The Overview composition chart accounts for `407.90 kg` across the four prototype component groups and excludes battery polymers (`GAP-PLA-001` unavailable), LFP cathode FePO₄/electrolyte, electric motor, inverter, glazing, and interior trim.
- **Gas Basis & Boundary Separation:** CO₂-only factors (such as crude steel `tcs` and wheel use-phase `B1–B7`) are explicitly labelled and never silently converted into CO₂e. `Module D` recycling credits are reported separately from `A1–A5` and `C1–C4`.
- **Missing Data Policy:** Unavailable inventory parameters and unquantified lifecycle stages are displayed as unavailable (`—`) and are never converted to zero.
- **Economic Optimization Scope:** Quantitative INR cost/capex data is unavailable in the current workbooks; the **Best-supported India-oriented pathway** uses transparent multi-criteria supply-chain scoring rather than unverified financial estimates.
- **Research Prototype Status:** Data values retain their workbook classifications (`Source verified`, `Verified secondary`, `Proxy`, `Estimated / scenario`) and do not constitute an independently verified EPD or regulatory certification.

---

## L. Team and Acknowledgements

- **Project Name:** Green Auto India
- **Team Name:** Belyy Prizrak
- **Team ID:** `TM-1BCF394C942`
- **Hackathon Challenge:** Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector

Developed by **Belyy Prizrak** for the Green Auto India Hackathon.
