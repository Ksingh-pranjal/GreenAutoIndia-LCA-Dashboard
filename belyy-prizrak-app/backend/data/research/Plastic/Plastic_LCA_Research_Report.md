# Plastic (`Polymers & Composites`) — India-Specific Automotive LCA Research & LCI Report

**Project:** Green Auto India (Challenge 2) — Team Belyy Prizrak (`TM-1BCF394C942`)  
**Material Category Assigned:** Plastic (Automotive Polymers & Composites)  
**Approved Prototype Scope:** 4-Wheeler EV — **EV Battery System ONLY** (`Chassis Backbone` = `NOT_APPLICABLE`; `Tyre System` = `NOT_APPLICABLE` except Nylon-6 tyre cord tracked in the Tyre branch; Vehicle Body/Bumpers/Interior Trims = `OUT_OF_SCOPE` per Project Definition v1.0 §3.1 & §3.3)  
**Primary Deliverable Workbook:** [plastic_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Plastic/plastic_LCA_master.xlsx)  
**Governing Rules:** [strict_rule.md](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/core_plan_rules/strict_rule.md) & [Belyy_Prizrak_Green_Auto_India_Project_Definition_v1.0.md](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/core_plan_rules/Belyy_Prizrak_Green_Auto_India_Project_Definition_v1.0.md)  
**Reference Date:** 2026-12-08  

---

## 1. Executive Summary

- **Prototype Scope Discipline:** Per `Belyy_Prizrak_Green_Auto_India_Project_Definition_v1.0.md` (§3.1 & §3.3), the current prototype models **only** (A) Structural Chassis Backbone, (B) EV Battery System, and (C) Tyre System (Wheel Rim + Rubber Tyre). Within this frozen scope, plastics are **excluded** from the structural chassis backbone (`0 kg`, `NOT_APPLICABLE`) and wheel rim/rubber tyre (`NOT_APPLICABLE`; Nylon-6 synthetic tyre cord is tracked in the Rubber Tyre branch). Plastics are relevant **exclusively to the EV Battery System** (pack trays/covers, module frames, HV connector housings, BMS enclosures, cell-to-cell thermal/dielectric liners, potting foams, and internal LV/HV cable sheathing), whose exact masses (kg) remain `UNRESOLVED` (`GAP-PLA-001`) until battery chemistry (LFP vs NMC) and pack capacity (kWh) are frozen.
- **India's Petrochemical & Polymer Supply Reality (`DCPC 2023`, `SRC-PLA-001`):** India produced **11,486.6 kt** of bulk polymers in FY 2022–23 (`89.1%` capacity utilisation across `12,893.9 kt` installed capacity) and imported **4,789.4 kt** (`30.5%` import share of `15,689.6 kt` apparent consumption). However, **import dependency is sharply bifurcated**:
  - **Commodity Polyolefins & PVC:** Domestic capacity is substantial (`PP`: `4,773.5 kt` prod / `27.8%` import share; `HDPE`: `1,717.9 kt` prod / `49.7%` import share; `LLDPE`: `2,424.4 kt` prod / `16.6%` import share; `LDPE`: `625.1 kt` prod / `33.5%` import share; `PVC`: `1,565.6 kt` prod / `27.4%` import share via **EDC/VCM**, *not* coal-acetylene).
  - **Engineering Plastics:** India is **43.7% import-dependent for ABS** (`148.9 kt` prod vs `115.2 kt` imports, with **100% imported styrene & acrylonitrile**), and **100% import-dependent for Polycarbonate (`PC`, `224.2 kt` imported; `0 kt` domestic capacity)**, **PBT (`7.9 kt` apparent consumption; `0 kt` domestic capacity)**, and **PA66 (`0 kt` domestic resin output)**.
- **Indian Primary Facility & Grid Benchmarks (`VERIFIED_OPENED`):**
  - **OPaL Dahej (`SRC-PLA-004`, Annual Report FY 2025–26):** Gate-to-gate Scope 1+2 intensity for its dual-feed cracker (`1,100 kt` ethylene, `400 kt` propylene) + `1,400 kt` PP/HDPE/LLDPE complex is **1.097 t CO₂/t saleable product** in FY 2025–26 (`1.010` in FY25; `1.050` in FY24). **Boundary Caveat:** Excludes upstream Scope 3 crude/naphtha/ethane extraction and cannot be used as a cradle-to-gate polymer EF.
  - **Indian Power Grid (`CEA v22.0`, `SRC-PLA-003`):** **0.675 kg CO₂/kWh** (FY 2025–26 Weighted Average incl. RES; FY 2024–25 = `0.710 kg CO₂/kWh`).
- **Regionalized Proxy LCI (`PROXY_NON_INDIAN`, `VERIFIED_OPENED`):** Because no Indian producer publishes ISO 14040/44 product-level cradle-to-gate LCIs (`GAP-PLA-002`), verified regionalized proxies are provided:
  - **Commodity Resins (`NIST/GREET 2024`, `SRC-PLA-002`):** `PP = 1.25` (China `1.29`, MENA `1.28`), `HDPE = 1.42` (China `1.52`, MENA `1.48`), `LDPE = 1.81` (China `1.95`, MENA `1.97`), `PET (PTA-route) = 1.92` (China), `PVC (EDC-route) = 2.40` (China) kg CO₂e/kg.
  - **Engineering Resins & Composites (`ICE v1.5 / Boustead 2005`, `PMC7818590`, `MDPI 2026`):** `ABS = 3.10`, `PA6 = 5.50` (CO₂ only; `~8.9` w/ N₂O+CH₄), `PA66 = 6.50` (CO₂ only — N₂O caveat), `PC = 6.00`, `PU (rigid foam) = 7.29`, `GFRP (epoxy) = 3.70` kg CO₂e/kg. **PBT is `BLOCKED`** (`GAP-PLA-005`).

---

## 2. Deliverable 1 — Plastic Material Classification

Strictly adhering to `strict_rule.md` §1.5, automotive plastics are classified by prototype relevance and evidence quality (`Material_Classification` sheet in [plastic_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Plastic/plastic_LCA_master.xlsx)):

| Material ID | Polymer Family | Category | Prototype Scope Status | EV Battery System Applications | General Auto Applications (`OUT_OF_SCOPE` for prototype) | Primary Processing | Indian LCA Data Status | Recommendation |
|---|---|---|---|---|---|---|---|---|
| `MAT-PLA-PP` | Polypropylene (PP / LGF-PP / FR-PP) | Commodity (Compounded) | `IN_PROTOTYPE_SCOPE` | Battery pack covers, structural trays, module separators | Bumpers, dashboards, door trims | Injection / compression moulding | DCPC + OPaL G2G; C2G proxy | **INCLUDE (Priority 1)** |
| `MAT-PLA-PE` | Polyethylene (HDPE, LDPE, LLDPE) | Commodity | `IN_PROTOTYPE_SCOPE` (Minor) | Coolant/vent tubing, LV wire insulation | Fuel tanks, fluid reservoirs | Blow moulding, extrusion | DCPC + OPaL G2G; C2G proxy | **INCLUDE (HDPE/LDPE)** |
| `MAT-PLA-ABS` | Acrylonitrile Butadiene Styrene (ABS / PC-ABS) | Engineering | `IN_PROTOTYPE_SCOPE` | BMS housings, module brackets (PC/ABS) | Consoles, grilles, mirror housings | Injection moulding, thermoforming | DCPC trade; Zero Indian LCA | **INCLUDE (Priority 2)** |
| `MAT-PLA-PA6` | Polyamide 6 (PA6 / PA6-GF) | Engineering | `IN_PROTOTYPE_SCOPE` | HV connector housings, cable ties (also Tyre cord) | Engine covers, intake manifolds | Injection moulding, extrusion | DCPC prod; Zero Indian LCA | **INCLUDE (w/ N₂O caveat)** |
| `MAT-PLA-PA66` | Polyamide 6,6 (PA66 / PA66-GF30) | Engineering | `IN_PROTOTYPE_SCOPE` | Battery module frames, end plates, HV brackets | Radiator end tanks, gears | Injection moulding | 0 kt domestic; Zero Indian LCA | **INCLUDE (w/ N₂O caveat)** |
| `MAT-PLA-PC` | Polycarbonate (PC / FR-PC) | Engineering | `IN_PROTOTYPE_SCOPE` | Thermoformed cell/module thermal & dielectric liners | Headlamp lenses, glazing | Thermoforming, injection moulding | 100% imported; Zero Indian LCA | **INCLUDE (Priority 2)** |
| `MAT-PLA-PBT` | Polybutylene Terephthalate (PBT) | Engineering | `IN_PROTOTYPE_SCOPE` | 400V–800V HV connectors, busbar holders (high CTI) | Sensor/ignition housings | Injection moulding | 100% imported; No LCI | **BLOCKED (`GAP-PLA-005`)** |
| `MAT-PLA-PU` | Polyurethane (PU / PUR) | Thermoset / Elastomer | `IN_PROTOTYPE_SCOPE` | Thermal gap-filling / potting foams | Seating foam, headliners, NVH | RIM, casting/foaming | Polyol trade only; Zero Indian LCA | **INCLUDE (Formulation caveat)** |
| `MAT-PLA-PVC` | Polyvinyl Chloride (PVC) | Commodity | `IN_PROTOTYPE_SCOPE` (Minor) | Internal LV/HV cable sheathing | Underbody coating, harnesses, seals | Extrusion, injection moulding | DCPC + NIST EDC proxy | **INCLUDE (Minor role)** |
| `MAT-PLA-PET` | Polyethylene Terephthalate (PET) | Engineering / Commodity | `OUT_OF_SCOPE` (Minor film) | Thin dielectric insulation films | Seat fabrics, carpets | Extrusion, SBM | Strong DCPC + NIST PTA proxy | **REFERENCE ONLY** |
| `MAT-PLA-GFRP` | Glass-Fibre Reinforced Polymer (GFRP) | Composite | `IN_PROTOTYPE_SCOPE` | Structural EV battery enclosure lids/trays | Leaf springs, body panels | Compression moulding, pultrusion | DCPC UPR only; MDPI proxy | **INCLUDE (EV enclosures)** |

---

## 3. Deliverable 2 — Indian Production and Supply Chain Report

All national capacity, production, and trade figures below are verified directly from **DCPC *Chemical and Petrochemicals Statistics at a Glance 2023*** (`SRC-PLA-001`, Tables 6, 8, 10, 24, 25, 28, in `'000 MT` = `kt` for FY 2022–23):

| Polymer / Intermediate | Installed Cap. (kt) | Production (kt) | Utilisation (%) | Imports (kt) | Exports (kt) | Apparent Cons. (kt) | Import Share (%) | Feedstock Route & Major Indian Producers |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **PP (inc. Co-polymer)** | 4,933.8 | 4,773.5 | 96.8% | 1,701.3 | 703.5 | 6,123.0 | 27.8% | Naphtha/Ethane/ROGC: RIL, IOCL, OPaL (`340 kt`), HMEL, HPL, BCPL |
| **LLDPE + HDPE (Swing)** | 5,158.1 | 4,142.3 | 80.3% | 2,104.5 | 219.8 | 6,137.0 | 34.3% | Gas/Naphtha cracker: RIL, OPaL (`2×360` swing + `340` HDPE), GAIL Pata, IOCL, HPL |
| — *HDPE* | *(in above)* | 1,717.9 | — | 1,628.4 | 140.1 | 3,276.3 | 49.7% | Ethylene polymerization |
| — *LLDPE* | *(in above)* | 2,424.4 | — | 476.1 | 79.7 | 2,860.7 | 16.6% | Ethylene + comonomer |
| **LDPE** | 610.0 | 625.1 | 102.5% | 278.4 | 145.3 | 830.9 | 33.5% | High-pressure ethylene: RIL |
| **PVC** | 1,500.0 | 1,565.6 | 104.4% | 590.6 | 1.9 | 2,155.2 | 27.4% | **EDC/VCM route** (`1,061.4 kt` EDC cons.): RIL, Chemplast Sanmar, Finolex, DCW |
| **ABS Resins** | 199.0 | 148.9 | 74.8% | 115.2 | 0.8 | 263.7 | 43.7% | **100% imported Styrene (`1,093 kt`) & ACN (`234 kt`)**: INEOS Styrolution, BEPL |
| **Nylon-6 / Nylon-6,6** | 83.5 | 68.7 | 82.3% | `DATA GAP` | `DATA GAP` | 68.7 | `DATA GAP` | Caprolactam (`129.6 kt` prod, `22.8 kt` imp): GSFC, FACT; PA66 = `0 kt` domestic |
| **PET Chips** | 2,622.6 | 1,254.3 | 47.8% | 116.2 | 326.4 | 1,207.3 | 9.6% | **PTA (`3,202 kt` prod) + MEG (`1,656 kt` prod)**: RIL, Indorama, Dhunseri, IVL |
| **Polycarbonate (PC)** | 0.0 | 0.0 | 0.0% | 224.2 | 6.0 | 221.3 | **100.0%** | **Zero domestic polymerization**; imported from S. Korea (`97.8 kt`), Saudi Arabia (`62.3 kt`) |
| **PBT** | 0.0 | 0.0 | 0.0% | ~7.9 | — | 7.9 | **100.0%** | **Zero domestic polymerization** |

**Key Supply Chain Distinction:** Indian-produced virgin polymer (e.g., RIL/OPaL/GAIL ethane- and naphtha-cracked polyolefins) and imported virgin polymer (Middle East gas-based vs East Asian naphtha/coal-based) have distinct upstream energy mixes and maritime transport burdens (`strict_rule.md` §19).

---

## 4. Deliverable 3 — Life Cycle Inventory (LCI) Dataset

All values below are expressed per **1 kg of polymer material at the factory gate** (unless noted). Full 29-field records are in the `LCI_Dataset` sheet of [plastic_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Plastic/plastic_LCA_master.xlsx).

| Material ID | Polymer & Type | GWP (`kg CO₂e/kg`) | Energy (`MJ/kg`) | System Boundary | Geography / Data Nature | Source & Verification |
|---|---|---:|---:|---|---|---|
| `MAT-PLA-IND-OPAL` | Mixed Polyolefins (PP/HDPE/LLDPE) — Virgin | `1.097` (`CO₂`) | `DATA GAP` | **Gate-to-gate (Scope 1+2 only)** | India (Dahej) — `INDIAN_PRIMARY` | `SRC-PLA-004` (`VERIFIED_OPENED`) |
| `MAT-PLA-PP-V` | PP — Virgin Resin | `1.25` (China `1.29`, MENA `1.28`) | `DATA GAP` | Cradle-to-gate | Cross-regional — `PROXY_NON_INDIAN` | `SRC-PLA-002` (`VERIFIED_OPENED`) |
| `MAT-PLA-HDPE-V` | HDPE — Virgin Resin | `1.42` (China `1.52`, MENA `1.48`) | `76.7` (`ICE`) | Cradle-to-gate | Cross-regional — `PROXY_NON_INDIAN` | `SRC-PLA-002` / `SRC-PLA-005` (`VERIFIED_OPENED`) |
| `MAT-PLA-LDPE-V` | LDPE — Virgin Resin | `1.81` (China `1.95`, MENA `1.97`) | `78.1` (`ICE`) | Cradle-to-gate | Cross-regional — `PROXY_NON_INDIAN` | `SRC-PLA-002` / `SRC-PLA-005` (`VERIFIED_OPENED`) |
| `MAT-PLA-PVC-V` | PVC (EDC-route) — Virgin | `2.40` (China EDC; WEU `2.22`, MENA `2.66`) | `77.2` (`ICE`) | Cradle-to-gate | Regional EDC — `PROXY_NON_INDIAN` | `SRC-PLA-002` / `SRC-PLA-005` (`VERIFIED_OPENED`) |
| `MAT-PLA-PET-V` | PET (PTA-route) — Virgin | `1.92` (China PTA; WEU `1.70`, MENA `2.07`) | `DATA GAP` | Cradle-to-gate | Regional PTA — `PROXY_NON_INDIAN` | `SRC-PLA-002` (`VERIFIED_OPENED`) |
| `MAT-PLA-ABS-V` | ABS — Virgin Resin | `3.10` (`CO₂` only) | `95.3` | Cradle-to-gate | Europe (2005) — `PROXY_NON_INDIAN` | `SRC-PLA-005` (`VERIFIED_OPENED`) |
| `MAT-PLA-PA6-V` | PA6 — Virgin Resin | `5.50` (`CO₂` only; `~8.9` w/ N₂O+CH₄) | `120.48` | Cradle-to-gate | Europe (2005) — `PROXY_NON_INDIAN` | `SRC-PLA-016` (`VERIFIED_OPENED`) |
| `MAT-PLA-PA66-V` | PA66 — Virgin Resin | `6.50` (`CO₂` only — N₂O caveat) | `138.6` | Cradle-to-gate | Europe (2005) — `PROXY_NON_INDIAN` | `SRC-PLA-005` (`VERIFIED_OPENED`) |
| `MAT-PLA-PC-V` | PC — Virgin Resin | `6.00` (`CO₂` only) | `112.9` | Cradle-to-gate | Europe (2005) — `PROXY_NON_INDIAN` | `SRC-PLA-005` (`VERIFIED_OPENED`) |
| `MAT-PLA-PBT-V` | PBT — Virgin Resin | `DATA GAP` | `DATA GAP` | Cradle-to-gate | `UNAVAILABLE` | `GAP-PLA-005` (`UNAVAILABLE`) |
| `MAT-PLA-PU-V` | PU — Rigid Foam (MDI/Polyol) | `7.29` (`6.47 / 0.887 kg`; ICE `3.0 CO₂`) | `72.1` (`ICE`) | Cradle-to-gate | Europe — `PROXY_NON_INDIAN` | `SRC-PLA-017` (`VERIFIED_OPENED`) |
| `MAT-PLA-GFRP-V` | GFRP (Epoxy + Glass Fibre) | `3.70` (`WDP = 1.3 m³ world eq`) | `68.3` (`PENRT`) | Cradle-to-gate (A1) | Europe — `PROXY_NON_INDIAN` | `SRC-PLA-008` (`VERIFIED_OPENED`) |
| `MAT-PLA-RHDPE` | Recycled HDPE (rHDPE) | `0.48` (`0.43–0.53`) | `28.5` | Gate-to-gate (Cut-off) | Global Lit. — `PROXY_NON_INDIAN` | `SRC-PLA-014` (`VERIFIED_OPENED`) |
| `MAT-PLA-RABS` | Recycled ABS Regrind | `0.146` (`~0.168` on India grid) | `0.172` (grind) | Gate-to-gate (Cut-off) | Germany — `PROXY_NON_INDIAN` | `SRC-PLA-009` (`VERIFIED_OPENED`) |
| `MAT-PLA-RPA66GF30` | Recycled PA66-GF30 Regrind | `0.152` (`~0.188` on India grid) | `0.278` (grind) | Gate-to-gate (Cut-off) | Germany — `PROXY_NON_INDIAN` | `SRC-PLA-009` (`VERIFIED_OPENED`) |
| `MAT-PLA-RPC` | Recycled PC Regrind | `0.146` | `0.169` (grind) | Gate-to-gate (Cut-off) | Germany — `PROXY_NON_INDIAN` | `SRC-PLA-009` (`VERIFIED_OPENED`) |

---

## 5. Deliverable 4 — Processing Dataset (Gate-to-Gate Conversion)

Polymer conversion impacts are strictly separated from resin production (`Processing_Dataset` sheet in [plastic_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Plastic/plastic_LCA_master.xlsx)). Electricity conversion emissions use India's official **CEA Version 22.0 FY 2025–26 Weighted Average Grid EF = `0.675 kg CO₂/kWh`** (`SRC-PLA-003`):

- **Injection Moulding (`PROC-PLA-INJ-01`):** Verified Ecoinvent Report No. 11 average (`SRC-PLA-006`, `PMC6164802`) = **`1.47 kWh/kg`**. Regionalized to India's FY26 grid: `1.47 × 0.675 =` **`0.992 kg CO₂/kg`** processed polymer. *(Note: Indian MSME cluster studies via SAMEEEKSHA/TERI [`SRC-PLA-007`] report `>50%` energy savings when replacing hydraulic presses with servo-driven machines, but exact cluster audit PDFs could not be opened due to SSL error — `SOURCE_FOUND_VALUE_UNCHECKED`.)*
- **GFRP Pultrusion / Winding (`PROC-PLA-GFRP-01`):** `SRC-PLA-008` cites **`0.57 kg CO₂e/kg`** for conventional pultrusion (EU electricity).
- **Extrusion, Blow Moulding, Thermoforming, Compression Moulding (`GAP-PLA-006`):** Marked **`DATA GAP` / `UNAVAILABLE`** because no open-access primary/database PDFs were opened and verified in this session (`strict_rule.md` Rule 4 prohibits using unverified search-snippet ranges).

---

## 6. Deliverable 5 — Transportation Dataset

All corridors below are **representative scenarios** (`SCENARIO`) using verified Indian emission factors (`Transport_Dataset` sheet):
- **Indian Road HDV (`>12 T` Diesel, `SRC-PLA-010`):** `0.7375 kg CO₂/km` ÷ `15 t` assumed payload (`ASM-PLA-003`) = **`0.04917 kg CO₂/t-km`**.
- **Indian Rail Freight (`SRC-PLA-011`):** **`0.00996 kg CO₂/t-km`**.

| Route ID | Leg | Representative Corridor | Mode | Distance (km) | GHG (`kg CO₂/kg polymer`) | Status |
|---|---|---|---|---:|---:|---|
| `TRN-PLA-01` | Domestic Resin → Tier-1 Moulder | Dahej (GJ) → Pune/Chakan (MH) | Road HDV (`>12 T`) | 420 | `0.02065` | `SCENARIO` (`VERIFIED_OPENED`) |
| `TRN-PLA-02` | Domestic Resin → Tier-1 Moulder | Dahej (GJ) → Chennai (TN) | Indian Rail | 1,550 | `0.01544` | `SCENARIO` (`VERIFIED_OPENED`) |
| `TRN-PLA-03` | Domestic Resin → Tier-1 Moulder | Dahej (GJ) → Chennai (TN) | Road HDV (`>12 T`) | 1,650 | `0.08113` | `SCENARIO` (`VERIFIED_OPENED`) |
| `TRN-PLA-04/05` | Imported Resin → Indian Port | GCC (`2,500 km`) / S. Korea (`8,000 km`) | Ocean Container | 2,500–8,000 | `DATA GAP` | `GAP-PLA-007` |
| `TRN-PLA-06` | Tier-1 Moulder → EV OEM | Local Industrial Park (e.g., Chakan → Pune) | Road HDV (`>12 T`) | 50 | `0.00246` | `SCENARIO` (`VERIFIED_OPENED`) |

---

## 7. Deliverable 6 — Recycling, End-of-Life (EoL) & Allocation

- **Indian Regulatory Frameworks (`VERIFIED_OPENED`):**
  1. **Plastic Waste Management (PWM) Rules 2016 & EPR Amendments (2022–2024):** CPCB reports **`4,136,188 TPA`** total plastic waste generated in India in FY 2022–23 (`SRC-PLA-012`, `PRID 2244106`). **Strict Rule:** Packaging EPR/recycling rates **must not** be applied to automotive engineering plastics.
  2. **Environment Protection (End-of-Life Vehicles) Rules, 2025 (`S.O. 98(E)`, eff. 01 Apr 2025, `SRC-PLA-013`, `PRID 2149276`):** Mandates OEM EPR targets and Registered Vehicle Scrapping Facilities (RVSFs) to depollute, dismantle, and route recovered materials to registered recyclers/co-processors, and non-recyclables to TSDFs. However, statutory EPR targets track **steel equivalent**, and **polymer-specific Indian ELV collection, sorting, and recycling yields are `UNAVAILABLE` (`GAP-PLA-008`)**.
- **Allocation Methodology (`strict_rule.md` §18):**
  - **Cut-off (`100:0`, Baseline `ASM-PLA-004`):** Virgin resin bears 100% of primary production burdens; recycled/regrind resin bears only collection, sorting, grinding/re-extrusion burdens (`rHDPE = 0.48 kg CO₂e/kg`, `rABS/rPC/rPA66GF30 regrind = 0.146–0.152 kg CO₂e/kg`). Prevents double counting and unverified EoL credits.
  - **Avoided-Burden (`0:100`) & Recycled-Content:** Documented as sensitivity scenarios only; prohibited as headline defaults until Indian ELV plastic recovery rates and substitution quality factors (`<1.0`) are verified.

---

## 8. Deliverable 7 — Research Gap Register

Full details are in `Research_Gaps` in [plastic_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Plastic/plastic_LCA_master.xlsx):

- **Critical Gaps (Block component-level or EoL-credit calculations):**
  - `GAP-PLA-001`: Exact EV battery pack polymer BOM & masses (kg) — `OPEN_DECISION` pending battery chemistry/kWh freeze.
  - `GAP-PLA-008`: Indian automotive ELV plastic collection, sorting yield, and ASR recycling/co-processing rates.
- **Major Gaps (Require documented proxies or block specific pathways):**
  - `GAP-PLA-002`: India-specific cradle-to-gate LCIs for virgin commodity polymers (PP, HDPE, LDPE, PVC, PET).
  - `GAP-PLA-003`: Modern GWP100 (`CO₂e`) cradle-to-gate LCIs for engineering plastics (PA6, PA66, ABS, PC) replacing 2005 CO₂-only ICE values.
  - `GAP-PLA-005`: Verified cradle-to-gate LCI for **PBT** (blocks PBT).
  - `GAP-PLA-006`: Verified gate-to-gate LCI for Extrusion, Blow Moulding, Thermoforming, and Compression Moulding.
- **Minor Gaps:** `GAP-PLA-004` (water & non-GHG emissions), `GAP-PLA-007` (maritime EF & OEM distances), `GAP-PLA-009` (chemical recycling LCI), `GAP-PLA-010` (post-FY23 DCPC statistics & Nylon-6 HS reconciliation).

---

## 9. Deliverable 8 — Verified Source Register

All 17 sources (`SRC-PLA-001` through `SRC-PLA-017`) with permanent URLs, publication/data years, exact pages/tables, and verification statuses are recorded in the `Source_Register` sheet of [plastic_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Plastic/plastic_LCA_master.xlsx).

---

## 10. Deliverable 9 — Calculation Readiness Assessment

| Polymer | Material ID | Readiness Status | Basis & Blocking Gaps |
|---|---|---|---|
| **PP / LGF-PP** | `MAT-PLA-PP` | **CONDITIONALLY READY** | 1 kg NIST 2024 proxy (`1.28–1.29 kg CO₂e/kg`) + IM (`0.992 kg CO₂/kg`) + DCPC/OPaL India supply ready; blocked at component/EoL level by `GAP-PLA-001`, `GAP-PLA-002`, `GAP-PLA-008`. |
| **PE (HDPE / LDPE)** | `MAT-PLA-PE` | **CONDITIONALLY READY** | 1 kg NIST 2024 proxy + rHDPE (`0.48`) ready; non-IM conversion blocked by `GAP-PLA-006`. |
| **PVC** | `MAT-PLA-PVC` | **CONDITIONALLY READY** | 1 kg NIST 2024 EDC-route (`2.40 kg CO₂e/kg`) ready; extrusion blocked by `GAP-PLA-006`. |
| **PET** | `MAT-PLA-PET` | **CONDITIONALLY READY** | 1 kg NIST 2024 PTA-route (`1.92 kg CO₂e/kg`) ready (reference polymer). |
| **ABS / PC-ABS** | `MAT-PLA-ABS` | **CONDITIONALLY READY** | Caveated 2005 CO₂-only proxy (`3.10`) + rABS (`0.146`) + IM ready; needs `CO₂e` update (`GAP-PLA-003`). |
| **PA6 & PA66** | `MAT-PLA-PA6` / `PA66` | **CONDITIONALLY READY** | Caveated 2005 CO₂-only proxy (`5.50` / `6.50`); **must** carry explicit N₂O caveat (`GAP-PLA-003`). |
| **PC** | `MAT-PLA-PC` | **CONDITIONALLY READY** | Caveated 2005 CO₂-only proxy (`6.00`) + rPC (`0.146`); thermoforming blocked by `GAP-PLA-006`. |
| **PU (Rigid Foam)** | `MAT-PLA-PU` | **CONDITIONALLY READY** | 1 kg PMC7818590 rigid foam (`7.29 kg CO₂e/kg`) ready; RIM/foaming LCI blocked by `GAP-PLA-006`. |
| **GFRP (Epoxy)** | `MAT-PLA-GFRP` | **CONDITIONALLY READY** | 1 kg MDPI 2026 (`3.70 kg CO₂e/kg`) + pultrusion (`0.57`) ready; compression moulding blocked by `GAP-PLA-006`. |
| **PBT** | `MAT-PLA-PBT` | **BLOCKED** | No verified open-access resin LCI (`GAP-PLA-005`). |
