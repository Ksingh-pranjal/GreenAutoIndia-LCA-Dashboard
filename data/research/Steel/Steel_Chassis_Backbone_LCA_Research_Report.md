# Steel Research Dataset & LCA Report — Passenger 4W EV Chassis Backbone (India)
**Project:** Belyy Prizrak | Green Auto India | Challenge 2  
**Material:** Steel | **Declared Vehicle Class:** Passenger 4-Wheeler Electric Vehicle (EV)  
**Target Component:** Chassis Backbone Only — EV skateboard/underbody longitudinal rails, cross-members, and front/rear sub-frames (engine, body panels, suspension, and battery pack excluded)  
**Methodology:** ISO 14040 / ISO 14044 Attributional LCA | **Date:** 2026-12-06 | **Dataset Version:** `v2.1` (`REVIEW_REQUIRED`)  
**Structured Workbook:** [steel_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/steel/steel_LCA_master.xlsx)

### Functional / Declared Units & Governance Terminology
- **Declared Unit (Crude Steel):** `1 metric tonne (1,000 kg)` of crude steel (`tcs`) at steelmelt-shop gate (used for route-level & corporate Scope 1+2 benchmarks; **not** equivalent 1:1 to finished coil).
- **Declared Unit (Finished Steel Coil):** `1 metric tonne (1,000 kg)` of finished coil (`tfs` — HRC, HRPO, CRC, or HDG) at rolling/coating mill gate (used for product-level cradle-to-gate LCI & Green Steel Taxonomy `< 2.2 tCO2e/tfs`).
- **Functional Unit (Component-Level, pending Gate 1):** `1 Passenger 4-Wheeler EV structural chassis backbone` (mass in kg and grade split pending `GAP-STL-001`).
- **Verification Status Definitions:** `VERIFIED_OPENED` (original PDF/Excel opened and exact value/page checked); `SOURCE_FOUND_VALUE_UNCHECKED` (credible source located, full document not yet opened); `UNAVAILABLE` (no usable value found; never treated as zero). **Data Nature:** `INDIAN_PRIMARY`, `INDIAN_SECONDARY`, `PROXY_NON_INDIAN`, `DERIVED`. **Application Status:** `CANDIDATE_APPLICATION`.

---

## 1. Executive Summary — Steel Relevance to the 4W EV Chassis Backbone

- **Declared Scope & Applicability:** Per team confirmation, the target vehicle is a **Passenger 4-Wheeler Electric Vehicle (EV)**, and the component boundary is the **structural chassis backbone** (underbody longitudinal rails, cross-members, rocker/battery-tray perimeter beams, and front/rear sub-frames). Candidate steel grades are flat hot-rolled pickled & oiled (HRPO), cold-rolled (CR), and galvanised/galvannealed (HDG/GA) steels under **IS 5986**, **JIS G3113 (SAPH440)**, **HSLA (EN 10149-2)**, and **Dual-Phase AHSS (DP590/DP780)**. Exact vehicle-specific steel mass (kg) and grade split remain `OPEN_DECISION` pending CAD/BOM confirmation (`GAP-STL-001`).
- **Indian Supply Reality:** India produced **144.299 MT** of crude steel in FY 2023–24, **152.180 MT** in FY 2024–25, and **124.551 MT** in Apr–Dec 2025–26 (capacity **218.445 MTPA** by Dec 2025; `SRC-MOS-AR-2026`, p. 1, 3; `VERIFIED_OPENED`). Route-wise FY24 crude steel split was **BOF 43% (61.61 MT)**, **EAF 22% (31.6 MT)**, and **IF/EIF 35% (51.1 MT)** (`SRC-MOS-GSI-2024`, p. 30). High-formability 4W EV automotive flat coils are supplied by integrated primary producers (Tata Steel, JSW Steel, AM/NS India, SAIL), not coal-DRI Induction Furnaces.
- **Raw Material & Import Dependence:** India is self-sufficient in iron ore (**277 MMT** FY24, **289 MMT** FY25; **225 MT** steel consumption), but **import-dependent for coking coal** (**58.81 MT** imported in FY24 out of **72 MT** consumed) and **partially import-dependent for scrap** (**8.69 MT** imported out of **33.36 MT** consumed in FY24). India was a **net importer of finished steel** in FY24 (**8.32 MT** imports vs **7.487 MT** exports) and FY25 (**9.551 MT** imports vs **4.858 MT** exports), shifting to a slight net exporter in quantity in Apr–Dec 2025–26 (**4.649 MT** imports vs **4.799 MT** exports; `SRC-MOS-AR-2026`, p. 3).
- **Environmental Benchmark:** India's national average crude steel emission intensity in FY24 was **2.54 tCO2/tcs** (vs **1.91 tCO2/tcs** global average). Route-wise Indian intensities range from **2.70–3.10 tCO2/tcs** (Coal DRI-EIF) and **2.20–2.60 tCO2/tcs** (BF-BOF) down to **1.40–1.60 tCO2/tcs** (Gas DRI-EAF) and **0.55–0.65 tCO2/tcs** (100% Scrap-EAF).
- **Readiness Gate:** Component-level LCA calculation is gated on confirming (1) 4W EV chassis backbone mass (kg) and grade split, (2) Indian stamping/welding energy & scrap yield, (3) specific plant-to-OEM transport distances, and (4) EoL allocation method (Cut-off vs Avoided-Burden).

---

## 2. Steel Applicability and Specification

All grades below are **candidate applications** for a **Passenger 4W EV chassis backbone** (`1_Steel_Applicability` in [steel_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/steel/steel_LCA_master.xlsx)).

| Spec ID | Steel Grade | Standard | Product Form | Candidate 4W EV Chassis-Backbone Application | Mechanical Properties | Manufacturing Route | Indian Availability | Status | Source ID |
|---|---|---|---|---|---|---|---|---|---|
| `MAT-STL-001` | Fe 360 / Fe 410 / Fe 490 (ISH320LA–750LA) | IS 5986:2017 | HR Sheet, Plate, Strip (HRPO) | Press-formed EV underbody longitudinal rails, cross-members, brackets | Yield ~330–510 MPa; cold forming & flanging | BF-BOF or EAF + HR + Pickling/Oiling | Domestic (Tata, JSW, AM/NS, SAIL) | `CANDIDATE_APPLICATION` | `SRC-BIS-IS5986` |
| `MAT-STL-002` | SAPH440 | JIS G3113 | HRPO Coil / Sheet | 4W EV sub-frame rails, cross-members, lower brackets | Min yield 305 MPa; min tensile 440 MPa (Tata Astrum/DigECA TDC); high formability | BF-BOF / EAF + HR + Pickling/Oiling | Domestic (Tata Astrum, JSW, AM/NS) | `CANDIDATE_APPLICATION` | `SRC-TSL-ASTRUM` |
| `MAT-STL-003` | DP590 / DP780 (AHSS) | EN 10346 / OEM Specs | CR / GI / GA / HRPO Coil | Crash-relevant 4W EV skateboard perimeter rails, rocker sills, cross-members | Min tensile 590 / 780 MPa; high energy absorption | BF-BOF / EAF + HR + CR + Annealing/CGL | Domestic (Tata up to 1200 MPa, AM/NS up to 1180 MPa); niche grades imported | `CANDIDATE_APPLICATION` | `SRC-AMNS-HR` |
| `MAT-STL-004` | HSLA 350 / 420 / 460 | EN 10149-2 / IS 5986:2017 | HRPO / CR Coil & Sheet | EV skateboard/underbody structural rails & battery-tray perimeter beams | Micro-alloyed (Nb, V, Ti); high yield & weldability | BF-BOF / EAF + Controlled Rolling | Domestic (Tata, JSW, AM/NS) | `CANDIDATE_APPLICATION` | `SRC-JSW-HR` |
| `MAT-STL-005` | Weldable HR Carbon Steel Grades | IS 10748:2025 (3rd Rev, MTD 04; supersedes 2004) | HR Plate, Sheet & Strip (Coil) for Welded Tubes | Hydroformed/ERW tubular sub-frame members | Weldable HR carbon steel; mandatory ISI mark under Steel QCO | BF-BOF or EAF + HR + Tube Forming | Domestic (SAIL, Tata, JSW) | `CANDIDATE_APPLICATION` | `SRC-BIS-IS10748` |
| `MAT-STL-006` | E250 / E350 / E410 | IS 2062 | HR Plate, Flat Bar, Section | Heavy brackets (secondary for 4W EV; primary for LCV/HCV) | Min yield 250 / 350 / 410 MPa | BF-BOF or EAF/IF + HR | Widely produced (Tata, SAIL, JSW, JSPL) | `CANDIDATE_APPLICATION` | `SRC-BIS-IS2062` |
| `MAT-STL-007` | YST 240 / 310 / 355 | IS 4923 | Cold-Formed Welded SHS / RHS | Tubular spaceframe/sub-frame (primarily LCV/bus; niche 4W EV) | Min yield 240 / 310 / 355 MPa | HR Coil → Cold Forming & ERW | Widely produced in India | `CANDIDATE_APPLICATION` | `SRC-BIS-IS4923` |

---

## 3. Indian Steel Industry and Relevant Supply Structure

- **National Scale (`SRC-MOS-AR-2026`, pp. 1–3; `SRC-MOS-GSI-2024`, pp. 26–30; `VERIFIED_OPENED`):**
  - Crude steel production: **144.299 MT** (FY24) → **152.180 MT** (FY25) → **124.551 MT** (Apr–Dec 2025–26 prov.). Capacity reached **218.445 MTPA** by Dec 2025.
  - Sectoral demand (CRISIL 2021 cited in `SRC-MOS-GSI-2024`, p. 28): Construction **43%**, Infrastructure **25%**, Engineering & Packaging **22%**, **Automotive 9%**, Defence **1%**.
- **Major Domestic Producers (`2_Producers_Facilities`):**
  - **Tata Steel Ltd (India):** **26.6 MTPA** installed capacity (Jamshedpur & Gamharia, JH; Kalinganagar 3 → 8 MTPA, Meramandali, NINL, OD). BF-BOF route; automotive HR/CR/AHSS up to 1200 MPa (`SRC-TSL-IR-2025`, p. 8, `VERIFIED_OPENED`).
  - **JSW Steel Ltd:** Vijayanagar (KA), Dolvi (MH; EIA for 10 → 15 MTPA expansion), Salem (TN). BF-BOF + Corex/DRI-EAF; SAPH440, HSLA, AHSS (`SRC-JSW-BRSR-2026`, `VERIFIED_OPENED`).
  - **SAIL:** 5 ISPs (Bhilai, Bokaro, Rourkela, Durgapur, IISCO Burnpur). BF-BOF route; IS 2062, IS 5986, IS 10748 (`SRC-SAIL-CSR-2026`, `VERIFIED_OPENED`).
  - **AM/NS India:** Hazira (Gujarat), **~9.6 MTPA** crude steel capacity (expanding to 15 MTPA). BF + Corex + Midrex Gas-DRI + EAF/CONARC/BOF; CGL for automotive AHSS up to 1180 MPa (`SRC-AMNS-WEB`, `SOURCE_FOUND_VALUE_UNCHECKED`).
  - **Secondary EAF & EIF Sectors:** **34 EAFs** (36.61 MTPA cap, 28.20 MT prod FY23) and **1,032 EIFs** (68.8 MTPA cap, 50.4 MT prod) (`SRC-MOS-GSI-2024`, pp. 106–107, `VERIFIED_OPENED`).

---

## 4. Domestic Raw Material Availability

- **Iron Ore:** Domestic extraction **277 MMT** (FY24) and **289 MMT** (FY25) (`SRC-MINES-2025`, `SOURCE_FOUND_VALUE_UNCHECKED`). Steel sector consumed **225 MT** in FY24 (~1.6 t processed ore/t steel). Hematite reserves **24,058 MT** (avg ~58% Fe, lump:fine 3:7); Magnetite **11,228 MT** (`SRC-MOS-GSI-2024`, p. 28, `VERIFIED_OPENED`).
- **Beneficiation & Pelletisation:** Beneficiation capacity **136.23 MTPA** (OD 35%, JH 23%, CG 19%). Pellet capacity **145.09 MTPA**; FY24 production **96.52 MT** (66.5% util.), exports **12.24 MT**, domestic use **84.28 MT** (`SRC-MOS-GSI-2024`, pp. 29, 156–157, `VERIFIED_OPENED`).
- **Non-Coking Coal & Natural Gas:** **72 MT** non-coking coal and **1,177 MMSCM** natural gas consumed in FY24 (`SRC-MOS-GSI-2024`, p. 28, Table 1.1).
- **Domestic Scrap:** **24.67 MT** consumed in FY24 (`SRC-MOS-GSI-2024`, p. 29, Fig 1.7).

---

## 5. Imported Raw Material Dependency

- **Coking Coal:** Steel sector consumed **72 MT** in FY24 (`SRC-MOS-GSI-2024`, p. 28). Imports were **58.81 MT** (FY24) and **57.58 MT** (FY25) (`SRC-COAL-2025`, `SOURCE_FOUND_VALUE_UNCHECKED`), led by Australia (~54%), USA, and Russia.
- **Ferrous Scrap:** **8.69 MT** imported in FY24 (~26% of 33.36 MT total scrap consumed; `SRC-MOS-GSI-2024`, p. 29).
- **Finished Steel Trade (`SRC-MOS-AR-2026`, p. 3, `VERIFIED_OPENED`):**
  - FY24: Imports **8.320 MT**, Exports **7.487 MT** (net importer).
  - FY25: Imports **9.551 MT**, Exports **4.858 MT** (net importer).
  - Apr–Dec 2025–26 (Prov.): Imports **4.649 MT**, Exports **4.799 MT**.

---

## 6. BF-BOF Pathway

- **Share:** **61.61 MT** (**43%** of FY24 crude steel); BF hot metal **87.0 MT** (**63%** of ironmaking; **71.8 MT** / **50%** of metallic charge) (`SRC-MOS-GSI-2024`, p. 30, `VERIFIED_OPENED`).
- **Process Inventory & Reconciled Energy Boundaries (`SRC-MOS-GSI-2024`, p. 104, Table 5.4 & Fig 5.2):**
  - **Current Indian Average BF-BOF SEC:** **6.0–6.5 Gcal/tcs** (midpoint **6.25 Gcal/tcs** = **26.17 GJ/tcs** using $1\text{ Gcal} = 4.1868\text{ GJ}$; plant range **5.4–7.2 Gcal/tcs**, inefficient plants **7.1 Gcal/tcs**, global average **4.5–5.0 Gcal/tcs**).
  - **Theoretical BAT Sub-Stage Breakdown (sums to 4.0 Gcal/tcs — do not mix with 6.25 Gcal/tcs Indian average):** Sintering (**0.5 Gcal/tcs**) + Cokemaking (**0.2 Gcal/tcs**) + Ironmaking/BF (**2.6 Gcal/tcs**; productivity **1.71–3.24 t/m³/day**, Coke rate **350–480 kg/thm**, PCI **60–199 kg/thm**, Total fuel **505–579 kg/thm**) + Steelmaking/BOF (**0.4 Gcal/tcs**; electricity **153.2 kWh/t**, p. 132) + Hot Rolling (**0.3 Gcal/tcs**; finishing electricity **105.6 kWh/t**, p. 132).
- **BF-BOF Emission Intensity (India):** **2.20–2.60 tCO2/tcs** (`SRC-MOS-GSI-2024`, p. 38, Table 1.7).

---

## 7. EAF and Scrap-Based Pathways

- **EAF Route (`SRC-MOS-GSI-2024`, pp. 30, 106–107, `VERIFIED_OPENED`):** 34 EAFs (36.61 MTPA cap, 28.20 MT FY23; **31.6 MT** / **22%** FY24). Charge mix: **40–80% scrap**, balance **DRI**. Electricity SEC: **420–775 kWh/t liquid steel** (Indian avg **~480 kWh/t** vs **~350 kWh/t** intl). Emission intensity: Gas-DRI EAF **1.40–1.60 tCO2/tcs**, SynGas-DRI EAF **2.50–2.90 tCO2/tcs**, 100% Scrap-EAF **0.55–0.65 tCO2/tcs**.
- **Coal-DRI + EIF Route (`SRC-MOS-GSI-2024`, pp. 30, 105–107, `VERIFIED_OPENED`):** 1,032 EIFs (68.8 MTPA cap, **51.1 MT** / **35%** FY24; 59% DRI + 41% scrap). EIF SEC **580–800 kWh/t** (avg **~680 kWh/t**); overall Coal-DRI EAF/IF SEC **7.0 Gcal/tcs** (**29.31 GJ/tcs**); emission intensity **2.70–3.10 tCO2/tcs**.

---

## 8. Downstream Steel Processing

For 4W EV chassis backbone manufacturing:
1. **Hot Rolling & Finishing (India):** Finishing electricity **105.6 kWh/t** (`SRC-MOS-GSI-2024`, p. 132); rolling thermal **0.2–0.4 Gcal/tcs** (pp. 104, 106).
2. **Pickling & Oiling (HRPO), Cold Rolling (CRC), Hot-Dip Galvanising (HDG):** Worldsteel Asia Eco-profiles (`PROXY_NON_INDIAN`, `VERIFIED_OPENED`, June 2023, EF3.0):
   - **Asia HRC** (`Hot-rolled-coil-Asia-Other.pdf`, p. 3): A1–A3 = **2.34 tCO2e/t** (Fossil energy 25.75 GJ/t; Net scrap 0.104 t/t).
   - **Asia CRC** (`Cold-rolled-coil-Asia-Other.pdf`, p. 3): A1–A3 = **2.78 tCO2e/t** (Fossil energy 31.04 GJ/t).
   - **Asia HDG** (`Hot-dip-galvanised-coil-Asia-Other.pdf`, p. 3): A1–A3 = **3.07 tCO2e/t** (Fossil energy 33.61 GJ/t; Net scrap 0.046 t/t).
3. **4W EV Stamping, Hydroforming, Welding & E-Coating:** India-specific process yield and electricity/gas data are `UNAVAILABLE` (`GAP-STL-002`).

---

## 9. Domestic and Imported Supply Pathway Comparison

| Pathway | Raw Material Origin | Steelmaking Location | Downstream Processing | Energy / Grid Basis | Key Data Gaps |
|---|---|---|---|---|---|
| **Pathway 1 (All-Domestic)** | Indian iron ore + domestic scrap/coal | Indian ISP / EAF | Indian rolling + Indian 4W EV OEM stamping | Indian captive coal (62.7% net power) + CEA Grid (**0.675–0.727 tCO2/MWh**) | Plant-specific rolling & stamping yield |
| **Pathway 2 (Imported Feedstock → Indian Steel)** | Indian iron ore + **imported coking coal** (Aus/USA/Rus) or **imported scrap** | Indian BF-BOF / EAF | Indian rolling + Indian 4W EV OEM stamping | Sea freight (`0.00253 kg CO2e/t-km` proxy) + Indian steelmaking & grid | Port-pair distances & foreign coal mining EF |
| **Pathway 3 (Imported Intermediate Coil → Indian Forming)** | Foreign ore & coal | Foreign mill (Asia/Global proxy: HRC 2.34, CRC 2.78, HDG 3.07 tCO2e/t) | Indian Tier-1 slitting, stamping, welding | **Foreign grid & route** | Origin-specific mill EPD & sea leg |
| **Pathway 4 (Imported Finished Chassis)** | Foreign ore & coal | Foreign mill | Foreign stamping/welding → Indian OEM assembly | Foreign grid & manufacturing | Complete foreign Tier-1 LCI (`UNAVAILABLE`) |

*Comparison Rule:* Direct ranking is **deferred** until 4W EV chassis mass, grade split, and compatible cradle-to-gate boundaries are established.

---

## 10. Energy and Emission Data

- **Indian National Grid (`SRC-CEA-2026`, User Guide v22.0, pp. 19–20, `VERIFIED_OPENED`):** Weighted average emission factor (incl. RES, captive, and cross-border transfers): **0.712** (FY22), **0.716** (FY23), **0.727** (FY24), **0.710** (FY25), and **0.675 tCO2/MWh** (FY26; coal stations avg **0.971 tCO2/MWh**).
- **Indian Steel Sector Electricity Mix (`SRC-MOS-GSI-2024`, p. 132, Table 6.10):** Net power (after WHR) = **62.7% CPP / 37.3% Grid** (ISPs **~85% CPP / 15% Grid**; SSIs **~40% CPP / 60% Grid**).
- **Producer Disclosures (`VERIFIED_OPENED`):**
  - **Tata Steel Standalone (India, FY25, `SRC-TSL-IR-2025`, p. 178):** Scope 1 = **61 MnT CO2e**, Scope 2 = **5 MnT CO2e**, Intensity = **3.2 tCO2e/tcs** (PwC assured). *(Consolidated Group headline `2.22 tCO2/tcs` includes Europe.)*
  - **JSW Steel (FY26, `SRC-JSW-BRSR-2026`, p. 353):** Scope 1 = **6,02,58,642.49 tCO2**, Scope 2 = **10,22,973.44 tCO2**, Intensity = **2.423 tCO2/tcs** (**2.436 tCO2/tcs** in FY25; Bureau Veritas assured).
  - **SAIL ISPs (`SRC-SAIL-CSR-2026`, pp. 15, 64–67; `SRC-SAIL-CSR-2025`, p. 69):** Specific CO2 = **2.53 tCO2/tcs** (FY24 & FY25, -1% in FY26); SEC = **6.18 Gcal/tcs** (FY26, best ever; 6.26 FY25, 6.30 FY24).
- **Green Steel Taxonomy (`SRC-MOS-TAX-2024`, G.S.R. 763(E), 12 Dec 2024, `VERIFIED_OPENED`):** Cutoff **< 2.2 tCO2e/tfs** (5-star <1.6, 4-star 1.6–2.0, 3-star 2.0–2.2); Scope 1 + Scope 2 + limited Scope 3 (agglomeration, beneficiation, purchased raw/intermediate materials; excludes upstream mining, downstream, transport); NISST nodal agency; BEE CCTS MRV.

---

## 11. Transportation

- **Indian Railways Freight (`SRC-IGHGP-RAIL-2015`, p. 8, `VERIFIED_OPENED`):** **0.00996 kg CO2/tonne-km** (FY15; 0.0095 in FY14).
- **Indian Road Freight (`SRC-IGHGP-ROAD-2015`, p. 32, `VERIFIED_OPENED`):** HDV (>12 T) **0.7375 kg CO2/vehicle-km** (tailpipe CO2 only; divide by payload in tonnes).
- **Sea Freight (`SRC-DEFRA-2024`, `Freighting goods` R139, `PROXY_NON_INDIAN`, `VERIFIED_OPENED`):** Bulk carrier (200,000+ dwt) = **0.00253 kg CO2e/tonne-km** (Tank-to-Wheel).
- **Distances:** Specific mine/port-to-plant and plant-to-OEM distances remain `UNAVAILABLE` (`GAP-STL-004`).

---

## 12. Recycling and End of Life

- **Scrap Flows (FY24, `SRC-MOS-GSI-2024`, pp. 28–30, 162, `VERIFIED_OPENED`):** Total scrap **33.36 MT** (**24.67 MT** domestic + **8.69 MT** imported); **21%** of metallic input (vs **31%** global).
- **ELV Policy Status (`SRC-MOS-GSI-2024`, pp. 162–163):** Steel Scrap Recycling Policy 2019 targets **70–80 MTPA** by 2030. MoRTH ELV Policy (Sep 2021) notified by 25 states + 2 UTs, but only **11 states** adopted in full spirit; non-mandatory scrapping limits RVSF utilisation.
- **Recovery & Allocation:** Global automotive recovery rate **90%** (`PROXY_NON_INDIAN`); Indian formal ELV chassis recovery rate `UNAVAILABLE` (`GAP-STL-005`). Worldsteel Asia Module D credits (`PROXY_NON_INDIAN`, 95% EoL RR): **-1.52 tCO2e/t** (HRC), **-1.57 tCO2e/t** (CRC), **-1.62 tCO2e/t** (HDG). Cut-off vs Avoided-Burden must not be mixed (`ASM-STL-004`).

---

## 13. Indian Availability and Import Analysis

| Metric | Numerator | Denominator | Value | Geography | Period | Source ID |
|---|---|---|---|---|---|---|
| Scrap share of metallic input (crude steel) | 30.1 MT scrap metallic charge | 144.3 MT total crude steel metallic input | **21%** | India | FY2023–24 | `SRC-MOS-GSI-2024` (p. 30, Fig 1.8) |
| Imported share of total scrap consumed | 8.69 MT imported scrap | 33.36 MT total scrap consumed (24.67 MT domestic + 8.69 MT imported) | **26.05%** (derived; p. 162 text rounds to ~25%) | India | FY2023–24 | `SRC-MOS-GSI-2024` (p. 29, Fig 1.7 & p. 162) |
| Coking coal import dependence | 58.81 MT imported coking coal | 72.0 MT steel-sector coking coal | **81.7%** (derived) | India | FY2023–24 | `SRC-COAL-2025` / `SRC-MOS-GSI-2024` |
| Finished steel import share of consumption | 9.551 MT finished imports | 152.129 MT finished consumption | **6.3%** (derived; FY24 was 6.1%) | India | FY2024–25 | `SRC-MOS-AR-2026` (p. 3) |
| Automotive-grade steel import share | `UNAVAILABLE` | `UNAVAILABLE` | `UNAVAILABLE` | India | FY2024–25 | `GAP-STL-006` |

---

## 14. Verified Emission-Factor Register

All 16 emission factors (`EF-STL-001` to `EF-TRN-003`) are catalogued in Sheet `8_Emission_Factors` of [steel_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/steel/steel_LCA_master.xlsx) and **strictly separated by pathway group**:
- **Crude-Steel Pathway (`tcs`):** `EF-STL-001` to `EF-STL-008` (Indian national/route benchmarks + corporate Scope 1+2).
- **Finished-Coil / Product Pathway (`tfs`):** `EF-STL-009` (India Green Steel Taxonomy `< 2.2 tCO2e/tfs`) and `EF-PRX-001` to `EF-PRX-003` (Worldsteel Asia HRC `2.34`, CRC `2.78`, HDG `3.07 tCO2e/t` — `PROXY_NON_INDIAN`).
- **Grid Electricity & Transport:** `EF-ELC-001` (CEA v22.0) and `EF-TRN-001` to `EF-TRN-003`.

---

## 15. Excel-Ready Structured Data Tables

All 13 required tables + `README_Goal_Scope` are populated in [steel_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/steel/steel_LCA_master.xlsx).

---

## 16. Sources and Exact References

All primary sources opened and verified (`VERIFIED_OPENED`): `SRC-MOS-GSI-2024`, `SRC-MOS-AR-2026`, `SRC-MOS-TAX-2024`, `SRC-CEA-2026`, `SRC-TSL-IR-2025`, `SRC-JSW-BRSR-2026`, `SRC-SAIL-CSR-2026`, `SRC-IGHGP-RAIL-2015`, `SRC-IGHGP-ROAD-2015`, `SRC-DEFRA-2024`, `SRC-WSA-HRC-ASIA` (plus CRC/HDG). Pending direct PDF open: `SRC-MINES-2025`, `SRC-COAL-2025`. Full metadata & update strategy in Sheet `11_Source_Register`.

---

## 17. Missing Data and Research Limitations

`GAP-STL-001` (4W EV chassis mass & grade split), `GAP-STL-002` (Indian stamping/welding energy & yield), `GAP-STL-003` (Indian grade-specific cradle-to-gate LCI), `GAP-STL-004` (plant-to-OEM distances), `GAP-STL-005` (Indian formal 4W ELV recovery rate), `GAP-STL-006` (HS-code automotive steel import share).

---

## 18. Assumptions and Proxy Requirements

`ASM-STL-001` (Passenger 4W EV declared; mass/grades open), `ASM-STL-002` (Corporate Scope 1+2 != cradle-to-gate LCA), `ASM-STL-003` (Worldsteel Asia HRC/CRC/HDG & DEFRA sea freight are `PROXY_NON_INDIAN`), `ASM-STL-004` (Cut-off vs Avoided-Burden separation).

---

## 19. Recommended Next Research Steps (Remaining Gates Before Component-Level Calculation)

1. **Gate 1 — Lock 4W EV Chassis Backbone BOM (`GAP-STL-001`):** Establish finished steel mass (kg) and grade-wise split (e.g., IS 5986 / SAPH440 / DP590 / HSLA) using CAD/BOM data or an approved reference 4W EV.
2. **Gate 2 — Establish Manufacturing, Grade LCI & Supply-Chain Inventory (`GAP-STL-002`, `GAP-STL-003`, `GAP-STL-004`):** Define specific Indian plant-to-OEM transport corridors, obtain stamping/welding energy consumption and material yield, and resolve the Indian grade-specific cradle-to-gate LCI gap (`GAP-STL-003`) via verified producer EPDs/datasheets or an explicitly approved proxy pathway.
3. **Gate 3 — EoL Allocation & Independent Review (`ASM-STL-005`):** Approve a single EoL allocation method (Cut-off vs Avoided-Burden) and complete independent peer review per `strict_rule.md`, Section 24.
