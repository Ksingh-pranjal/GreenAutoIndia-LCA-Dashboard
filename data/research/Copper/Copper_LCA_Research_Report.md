# Copper (`Cu`) — India-Specific Automotive LCA Research & LCI Report

**Project:** Green Auto India (Challenge 2) — Team Belyy Prizrak  
**Material Assigned:** Copper (`Cu`, CAS 7440-50-8)  
**Approved Prototype Scope:** 4-Wheeler EV — **Battery System ONLY** (Chassis Backbone = N/A; Tyre System = N/A; Traction Motor, Power Electronics & Vehicle-Level Harness = OUT OF SCOPE per Project Definition v1.0)  
**Primary Deliverable Workbook:** [copper_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Copper/copper_LCA_master.xlsx)  
**Governing Rules:** [strict_rule.md](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/core_plan_rules/strict_rule.md) & [Belyy_Prizrak_Green_Auto_India_Project_Definition_v1.0.md](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/core_plan_rules/Belyy_Prizrak_Green_Auto_India_Project_Definition_v1.0.md)  
**Reference Date:** 2026-12-08

---

## 1. Executive Summary

- **Prototype Scope Discipline:** Per `Belyy_Prizrak_Green_Auto_India_Project_Definition_v1.0.md` (§3.1 & §3.3), the current prototype covers **only** (A) Structural Chassis Backbone, (B) EV Battery System, and (C) Tyre System (Wheel Rim + Rubber Tyre). Copper is **not** a structural chassis backbone or tyre/rim material (`0 kg`, `NOT_APPLICABLE`), and **EV traction motors, inverters/OBC, and vehicle-level wiring harnesses are explicitly `OUT_OF_SCOPE`**. Within the approved prototype, copper is relevant **exclusively to the EV Battery System** (anode current collector foil, internal module/pack busbars, and internal pack HV/LV BMS wiring), whose exact mass (kg) remains `UNRESOLVED` (`GAP-CU-001`) until battery chemistry (LFP vs NMC) and pack capacity (kWh) are frozen.
- **India's Structural Copper Reality:** India is **>90% import-dependent for copper concentrates** (`1,016,303 t` imported vs `125,230 t` domestically produced in FY 2023–24, of which `23,188 t` was exported; `SRC-CU-002`) and **44.17% import-dependent for refined copper cathodes** (`372,953 t` imported vs `844,375 t` apparent refined consumption in FY 2023–24; `SRC-CU-002`). Total apparent copper usage including direct scrap melting and semis reached **1.718 MT** in FY 2023–24 (`SRC-CU-005`).
- **Verified Indian Mining & Beneficiation Footprint:** Hindustan Copper Limited (HCL, 100% of domestic copper ore mining) reported assured Scope 1+2 emissions of **116,824.43 tCO2e** in FY 2024–25 (`0.0336 tCO2e/t ore`, energy intensity `0.193 GJ/t ore`, water `3.228 kL/t ore`, tailings `0.921 t/t ore`; `SRC-CU-004`). Normalised by HCL's FY 2024–25 metal-in-concentrate (MIC) output (`25,241 t Cu`; `SRC-CU-003`), Indian mining + beneficiation gate-to-gate Scope 1+2 intensity is **4.628 kg CO2e/kg Cu in concentrate** (excluding Scope 3 consumables).
- **Verified Proxy Emission Factors (`PROXY_NON_INDIAN`):** Because Indian facility-level cradle-to-gate product LCIs for smelting/refining and downstream fabrication are unavailable (`GAP-CU-004`, `GAP-CU-006`), this database provides two critically reviewed EF 3.1 proxies:
  1. **Global Copper Cathode (ICA 2026, `SRC-CU-001`):** **3.638 kg CO2e/kg cathode** (cradle-to-gate, 66% pyro / 34% hydro; Fossil GWP = `3.515 kg CO2e/kg`).
  2. **European Copper Wire Rod, 37% Recycled Content (Aurubis EFD 2026, `SRC-CU-006`):** **1.907 kg CO2e/kg rod** (vs ICA 2019 global wire rod benchmark **3.622 kg CO2e/kg**).

---

## 2. Copper Applications in the Approved Prototype

Strictly adhering to `strict_rule.md` §1.5 (no scope expansion by assumption), copper applications are classified into **In-Prototype Scope** and **Excluded / Out-of-Scope**:

| App ID | Component Group | Application | Copper Grade / Spec | Physical Form | Mass (kg) | Functional Unit | Status & Source |
|---|---|---|---|---|---|---|---|
| `APP-CU-001` | EV Battery System | Anode Current Collector Foil | Electrodeposited Cu Foil (≥99.8% Cu, C11000/Cu-OF, 6–10 µm) | Rolled / ED Foil | `UNRESOLVED` | 1 EV Battery Pack | `OPEN_DECISION` (`GAP-CU-001`) |
| `APP-CU-002` | EV Battery System | Module & Pack Busbars / Cell Interconnects | Cu-ETP / C11000 (IS 1897 / IS 613) | Flat Strip / Busbar | `UNRESOLVED` | 1 EV Battery Pack | `OPEN_DECISION` (`GAP-CU-001`) |
| `APP-CU-003` | EV Battery System | Internal Pack HV/LV & BMS Wiring Harness | Cu-ETP Annealed Wire (IS 12444:2020 / IS 694) | Insulated Multi-strand Wire | `UNRESOLVED` | 1 EV Battery Pack | `OPEN_DECISION` (`GAP-CU-001`) |
| `APP-CU-EXCL-01` | Chassis Backbone | Structural Chassis Backbone | N/A | N/A | `0` | 1 Chassis Backbone | `NOT_APPLICABLE` (`SRC-CU-011`) |
| `APP-CU-EXCL-02` | Tyre System | Wheel Rim & Rubber Tyre | N/A | N/A | `0` | 1 Rim + 1 Tyre | `NOT_APPLICABLE` (`SRC-CU-011`) |
| `APP-CU-EXCL-03` | Powertrain & Body | Traction Motor Windings, Inverter, OBC, DC-DC, Vehicle Harness, Charging Port | Cu-ETP Magnet Wire & HV Cable | Enamelled Wire & Cable | Excluded | 1 Vehicle | `OUT_OF_SCOPE` (`SRC-CU-011` §3.1.A, §3.3) |

---

## 3. Indian Copper Supply Chain

### 3.1 Reserves, Mining & Concentrate Production
- **Reserves & Resources (`SRC-CU-002`, Table 1, p. 282):** As on 01.04.2020 (UNFC), India's total copper ore resources are **1,660.87 Mt** (`12.20 Mt` Cu metal), of which only **163.89 Mt (9.87%)** are Reserves (`2.16 Mt` Cu metal). State-wise ore resources: **Rajasthan (52.25%)**, **Madhya Pradesh (23.28%)**, **Jharkhand (15.14%)**, others (9.33%).
- **Domestic Ore & Concentrate (`SRC-CU-002`, Tables 4–7; `SRC-CU-003`, p. 32):** **Hindustan Copper Limited (HCL)** is India's sole primary copper miner (100% public sector).
  - **FY 2023–24 (P):** `3,782,256 t` ore mined (`0.83% Cu`, `31,292 t` Cu content); `3,599,725 t` treated (`0.84% Cu`); **125,230 t concentrate** produced (`23.24% Cu` — MP 55.8%, RJ 44.2%).
  - **FY 2024–25:** `34.74 lakh tonnes` (`3,474,000 t`) ore mined; **25,241 t MIC** produced (MCP underground: `27.252 lakh t`; KCC impacted by Kolihan winder breakdown; ICC Surda resumed Oct 2024).

### 3.2 Domestic Smelting, Refining & Import Dependency
- **Domestic Cathode Production (`SRC-CU-002`, Table 12, p. 286):** India produced **509,429 t** of copper cathodes in FY 2023–24 (down 8.1% from `554,241 t` in FY 2022–23):
  - **Hindalco Industries (Birla Copper, Dahej, Gujarat):** **368,103 t** (72.26%) — 500,000 TPA smelter/refinery relying on **imported copper concentrates**.
  - **Vedanta Ltd (Silvassa, D&NH):** **141,326 t** (27.74%) — refinery relying on **imported copper anodes** (Tuticorin 400 ktpa smelter closed since May 2018).
  - **Hindustan Copper Ltd (ICC Ghatsila & GCP Jhagadia):** **0 t** cathode in FY24–FY25 (own smelting/refining suspended; HCL sells concentrate directly).
  - **Kutch Copper Ltd (Adani Enterprises, Mundra, Gujarat):** Commissioned Phase 1 (**500,000 TPA** cathode) in March 2024 and secured LME Grade-A registration in mid-2025; Phase 2 (+0.5 MTPA) planned by 2029 (`SRC-CU-005`, pp. 56, 104).
- **Trade & Apparent Consumption (`SRC-CU-002`, Tables 14, 17, 21, pp. 289–292):**
  - **Concentrate Imports (FY 2023–24 P):** **1,016,303 t** (Indonesia 31.9%, Chile 27.7%, Peru 9.8%, Australia 7.3%, Panama 5.9%, PNG 5.8%, others 11.6%). Concentrate exports: `23,188 t` (100% to China).
  - **Refined Copper Apparent Consumption (FY 2023–24 P):** `509,429 t (Prod) + 372,953 t (Imports) - 38,007 t (Exports)` = **844,375 t** (**44.17% import share** of apparent refined consumption).
  - **Total Apparent Copper Usage (FY 2023–24):** **1.718 MT** (`SRC-CU-005`, p. 11/88), with the balance above refined cathode met by direct scrap melting and net semis imports.

---

## 4. Mining and Production Inventory

### 4.1 Indian Mining & Beneficiation (`HCL BRSR 2025-26`, `SRC-CU-004`, Assured by ISSPL)
- **Energy (FY 2024–25):** Total **670,973 GJ** (`32,994 GJ` renewable electricity + `533,008 GJ` non-renewable electricity + `104,971 GJ` fuel) = **0.193 GJ/t ore** (FY 2025–26: `743,568.26 GJ` = `0.202 GJ/t ore`).
- **Water (FY 2024–25):** Total consumption **11,214,903 kL** (withdrawal `11,420,715 kL`; discharge `205,812.34 kL`) = **3.228 kL/t ore** (FY 2025–26: `16,237,280 kL` = `4.421 kL/t ore`). MCP and KCC operate Zero Liquid Discharge (ZLD) recirculation systems.
- **GHG Emissions (Scope 1 + 2, FY 2024–25):** Scope 1 = **9,186.43 tCO2e**; Scope 2 = **107,638 tCO2e**; Total = **116,824.43 tCO2e** (**0.0336 tCO2e/t ore**; FY 2025–26: `120,564.08 tCO2e` = `0.0328 tCO2e/t ore`).
- **Waste / Tailings (FY 2024–25):** **3,197,624.88 t** copper tailings (`0.921 t waste/t ore`; FY 2025–26: `3,551,623.55 t` = `0.97 t/t ore`, with `951,579.5 t` used in paste backfill/other disposal and `2,600,044.5 t` landfilled).

### 4.2 Smelting & Refining Inventory
- **Indian Facility Boundary Caveat:** Hindalco's Standalone Copper segment (Birla Copper, Dahej) reported combined Scope 1+2 emissions of **0.85 MtCO2e** in FY 2023–24 (`SRC-CU-007`, `SOURCE_FOUND_VALUE_UNCHECKED`), alongside `368,103 t` cathode and `282,855 t` CCWR output (`SRC-CU-002`). Per `strict_rule.md` §13, this corporate segment total **cannot** be treated as a cradle-to-gate product EF because it aggregates co-products (H2SO4, phosphoric acid/DAP, precious metals) and excludes Scope 3 upstream concentrate mining/shipping.
- **Global Proxy (`ICA 2026`, `SRC-CU-001`):** Cradle-to-gate global cathode (99.99% Cu) requires `41,840 MJ/t` fossil resource use, `914.8 m3/t` fresh water input (`5,607.77 m3 world eq` AWARE), emits `2.46 kg SO2/t` and `8,127 kg tailings/t`, and has GWP100 = **3,638.01 kg CO2e/t** (`Scope 1: 22%, Scope 2: 27%, Scope 3: 51%` of fossil GWP).

---

## 5. Processing Inventory (Automotive Semi-Fabrication)

Per the research rules, downstream processes are **not** combined into one generic factor:

1. **Continuous Cast Copper Rod (CCR, 8 mm, IS 12444:2020):** India produced **469,414 t** CCWR in FY 2023–24 (`Hindalco 282,855 t`; `Vedanta Silvassa 186,559 t`; `SRC-CU-002` Table 11), plus `15,218 t` tolling CCR at HCL Taloja in FY 2024–25 (`SRC-CU-003` p. 32). HCL Taloja reused `14.00%` (FY25) / `13.66%` (FY26) quality-rejected CCR internally (`SRC-CU-004` p. 17). Verified EF 3.1 proxy: **Aurubis EFD 2026** (`1.907 kg CO2e/kg` at 37% recycled content, `22.29 MJ/kg` fossil energy) vs **ICA 2019 Global Rod** (`3.622 kg CO2e/kg`, `40.5 MJ/kg`).
2. **Copper Wire Drawing & Annealing (`PROC-CU-05`):** Cold drawing of 8 mm CCR to fine multi-strand BMS/HV harness wire. Gate-to-gate Indian LCI unavailable (`GAP-CU-006`); Ecoinvent `wire drawing, copper` regionalised to CEA grid (`0.675 kg CO2/kWh`) required.
3. **Copper Strip & Busbar Rolling (`PROC-CU-06`):** Hot/cold rolling, slitting, and punching of Cu-ETP busbars. Gate-to-gate Indian LCI and stamping scrap yield unavailable (`GAP-CU-006`, `GAP-CU-008`).
4. **Electrodeposited (ED) Copper Foil (`PROC-CU-07`):** High-electricity acid dissolution and drum electroplating for 6–10 µm EV battery anode foil. Indian LCI unavailable (`GAP-CU-006`); GREET/Ecoinvent LCI required.

---

## 6. Transportation Inventory

All corridors below are **representative scenarios** (`ASM-CU-004`) using verified Indian rail (`0.00996 kg CO2/tkm`, `SRC-CU-009`), Indian road HDV (`0.7375 kg CO2/km` ÷ `15 t` assumed payload = `0.04917 kg CO2/tkm`, `SRC-CU-008`), and UK DESNZ 2024 maritime EFs (`SRC-CU-010`):

| Route ID | Corridor | Mode | Distance (km) | Contained Cu Emissions (kg CO2e/kg Cu) |
|---|---|---|---|---|
| `TRN-CU-01` | Malanjkhand (MP) → Dahej (GJ) | Indian Rail | 950 | `0.0407` (4.30 kg conc/kg Cu) |
| `TRN-CU-02` | Indonesia → Dahej/Mundra Port | Ocean Bulk (35–59.9k dwt) | 5,500 | `0.1319` (24.06% Cu conc) |
| `TRN-CU-03` | Chile → Dahej/Mundra Port | Ocean Bulk (35–59.9k dwt) | 18,500 | `0.4437` (24.06% Cu conc) |
| `TRN-CU-04` | Japan/Tanzania → JNPT/Mundra | Ocean Container (5–7.9k TEU) | 8,500 | `0.1429` (99.99% Cu cathode) |
| `TRN-CU-05` | Dahej/Silvassa → Pune/Chakan | Road HDV (>12 T, 15 t) | 420 | `0.0207` |
| `TRN-CU-06` | Dahej/Mundra → Chennai | Indian Rail | 1,550 | `0.0154` |
| `TRN-CU-07` | Dahej/Mundra → Chennai | Road HDV (>12 T, 15 t) | 1,650 | `0.0811` |

---

## 7. Recycling and End-of-Life Analysis

- **Indian Secondary Supply:** India imported **197,224 t** of copper scrap (excl. brass/bronze) in FY 2023–24 (`SRC-CU-002` p. 292) and **310,000 t** of all copper-bearing scrap (`SRC-CU-005` p. 107). Secondary/direct-melted scrap meets ~42% of total domestic copper demand, but **secondary refining into LME Grade-A cathode is negligible (<5%)** (`SRC-CU-005` p. 62, 107), and HCL's 50 ktpa secondary smelter at GCP Jhagadia is currently non-operational (`SRC-CU-004` p. 3).
- **Automotive-Grade Suitability:** Direct-melted unrefined old scrap **cannot** meet `IS 12444:2020` / `Cu-ETP1` electrical conductivity or `99.8–99.99% Cu` battery anode foil purity without secondary smelting + electrorefining. Clean prompt/new Cu-ETP scrap can be remelted directly.
- **Regulatory Framework:** MoEFCC **ELV Rules 2025** (`S.O. 98(E)`, effective 01 Apr 2025, `SRC-CU-013`) mandate RVSFs to segregate and route recovered copper to registered recyclers; **Battery Waste Management Rules 2022** (`SRC-CU-014`) mandate 70% (FY25), 80% (FY26), and 90% (FY27+) EV battery recovery. Vehicle copper scrap enters the recycling stream after **15–20 years** (`SRC-CU-005` p. 11).
- **Allocation Methodology (`GAP-CU-010`):** Cut-off (`100:0`, used by Aurubis EFD 2026) vs Avoided-Burden (`0:100`) remains an `OPEN_DECISION`. Cut-off inputs must **never** be combined with Avoided-Burden EoL credits.

---

## 8. LCA Emission Factors Summary

| EF ID | Activity / Product | Value | Unit | Method / Basis | Geography | Year | Classification | Source ID |
|---|---|---|---|---|---|---|---|---|
| `EF-CU-001` | India Grid Electricity (Weighted Avg) | `0.675` | kg CO2/kWh | CEA v22.0 | India | FY25–26 | `INDIAN_PRIMARY` | `SRC-CU-012` |
| `EF-CU-006` | HCL Mining & Beneficiation (S1+S2) | `0.0336` | kg CO2e/kg ore | SEBI / CEA v21 | India (HCL) | FY24–25 | `INDIAN_PRIMARY` | `SRC-CU-004` |
| `EF-CU-007` | HCL Cu in Concentrate (S1+S2) | `4.628` | kg CO2e/kg Cu | Derived (S1+S2/MIC) | India (HCL) | FY24–25 | `DERIVED` | `SRC-CU-004` |
| `EF-CU-008` | Cu Concentrate (24.06% Cu) | `0.8797` | kg CO2e/kg conc | EF 3.1 Total | Global | 2023 | `PROXY_NON_INDIAN` | `SRC-CU-001` |
| `EF-CU-009` | Refined Cu Cathode (99.99% Cu) | `3.6380` | kg CO2e/kg cathode | EF 3.1 Total | Global | 2023 | `PROXY_NON_INDIAN` | `SRC-CU-001` |
| `EF-CU-010` | Cu Wire Rod (37% Recycled) | `1.9070` | kg CO2e/kg rod | EF 3.1 | Europe | 2025 | `PROXY_NON_INDIAN` | `SRC-CU-006` |

---

## 9. Source References

All 14 sources (`SRC-CU-001` to `SRC-CU-014`) with full 19-field metadata are recorded in the `Source_Register` sheet of [copper_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Copper/copper_LCA_master.xlsx). Key downloaded primary documents in `documents_downloaded/copper/`:
- `IMYB_2024_Copper.pdf` (`SRC-CU-002`), `HCL_Annual_Report_2024_25.pdf` (`SRC-CU-003`), `HCL_BRSR_2024_25_BSE.pdf` (`SRC-CU-004`), `Mines_Copper_Vision.pdf` (`SRC-CU-005`), `ICA_Cathode_Profile.pdf` (`SRC-CU-001`), `Aurubis_Rod_EPD.pdf` (`SRC-CU-006`).

---

## 10. Research Gaps (`GAP-CU-001` to `GAP-CU-010`)

Full details are logged in `Research_Gaps` in [copper_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Copper/copper_LCA_master.xlsx):
- **OPEN (6):** `GAP-CU-001` (Prototype Battery Cu BOM), `GAP-CU-005` (Indian secondary Cu LCI & recycled share), `GAP-CU-006` (Wire drawing, busbar rolling & ED Cu foil LCI), `GAP-CU-008` (Indian fabrication yields/scrap), `GAP-CU-009` (Empirical EV battery Cu recovery rate), `GAP-CU-010` (Cut-off vs Avoided-Burden lock).
- **PARTIALLY RESOLVED (4):** `GAP-CU-002` (FY24 trade shares verified; FY25–26 Kutch Copper update pending), `GAP-CU-003` (HCL Scope 1+2 verified; Scope 3 consumables pending), `GAP-CU-004` (Production verified; Dahej/Mundra gate-to-gate product LCI pending), `GAP-CU-007` (Indian rail/road EFs verified; actual OEM/supplier locations pending).

---

## 11. Assumptions and Limitations

1. **No Fabrication Lumping:** Rod casting, wire drawing, busbar rolling, and ED Cu foil are kept separate; missing unit processes are flagged `UNAVAILABLE` rather than filled with arbitrary estimates.
2. **Corporate Intensity Boundary:** Hindalco's `0.85 MtCO2e` Copper segment Scope 1+2 figure is quarantined from product calculations because it includes non-copper co-products and excludes Scope 3.
3. **Transport Scenarios:** Corridor distances (`950 km` rail, `5,500–18,500 km` sea, `420–1,650 km` road) and `15 t` HDV payload are representative scenarios (`SCENARIO_ONLY`) until OEM/Tier-1 plants are fixed.

---

## 12. Final Recommendations & Research Decision

1. **Fully Supported by Indian Data:** National reserves, ore/concentrate/cathode/CCWR production (`IMYB 2024`), import shares (`44.17%` refined, `>90%` concentrate), HCL mining & beneficiation Scope 1+2 energy/water/tailings/GHG (`HCL BRSR 2025-26`), CEA grid EF (`0.675 kg CO2/kWh`), and Indian rail/road freight EFs.
2. **Requires International Proxies (`PROXY_NON_INDIAN`):** Primary cathode cradle-to-gate (`ICA 2026`: `3.638 kg CO2e/kg`), wire rod (`Aurubis 2026`: `1.907 kg CO2e/kg` at 37% recycled; `ICA 2019`: `3.622 kg CO2e/kg`), ocean shipping (`DESNZ 2024`), and pending Ecoinvent unit processes for wire drawing, busbar rolling, ED Cu foil, and secondary refining.
3. **Unresolved:** Prototype battery Cu BOM (`GAP-CU-001`), Indian smelter/refinery gate-to-gate LCI (`GAP-CU-004`), ED Cu foil & wire drawing LCI (`GAP-CU-006`), and EoL allocation lock (`GAP-CU-010`).
4. **Ready for Calculation Engine:** `CALC-CU-001` through `CALC-CU-007` in `Calculation_Ready_Data` (`1 kg` unit basis). `CALC-CU-008` (total pack Cu footprint) is `GATED_UNRESOLVED`.
5. **Requires Manual Database Entry:** Hindalco IAR/BRSR facility breakdowns (`SRC-CU-007`), MoEFCC ELV/BWM gazette PDFs (`SRC-CU-013`, `SRC-CU-014`), and licensed Ecoinvent 3.x datasets.
6. **Confidence Level:** **High** for Indian macro supply chain and HCL mining/beneficiation; **Medium** for cradle-to-gate cathode/rod (using critically reviewed EF 3.1 global/EU proxies); **Low / Gated** for final EV battery pack copper total until `GAP-CU-001` and `GAP-CU-006` are closed.
7. **Highest-Impact Next Steps:** (a) Freeze prototype battery chemistry (LFP vs NMC) & kWh; (b) extract Ecoinvent 3.x / GREET LCI for ED copper foil and wire drawing regionalised with CEA `0.675 kg CO2/kWh`; (c) lock Cut-off vs Avoided-Burden allocation across all team materials.

---

## 13. Declared Scenario Baseline (For Immediate Prototype Engine Execution)

To unblock end-to-end calculation testing while `GAP-CU-001`, `GAP-CU-006`, and `GAP-CU-010` await formal team lock, the following **`[SCENARIO_ONLY]`** selections are declared in `Assumptions` (`ASM-CU-006`, `ASM-CU-007`) and `Calculation_Ready_Data` (`CALC-CU-008-SCN`) of [copper_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Copper/copper_LCA_master.xlsx):

1. **Prototype EV Battery Reference Case (`ASM-CU-006`):** `1 × 40 kWh LFP (400 V)` pack (representative mass-market Indian 4W EV, aligned with `Lithium_Material_LCI_Report.md`). Scenario copper mass = **`41.0 kg Cu/pack`** (`36.0 kg` 8 µm anode Cu foil @ `0.90 kg/kWh` + `3.5 kg` Cu-ETP busbars + `1.5 kg` internal pack HV/LV harness; `SCENARIO_ONLY`).
2. **Supply & Transport Corridor (`CALC-CU-006`):** Imported Indonesian concentrate (`5,500 km` bulk carrier, `TRN-CU-02`) → Dahej/Mundra smelting/refining → West India OEM (`420 km` HDV road, `TRN-CU-05`) = **`0.1526 kg CO2e/kg Cu`**.
3. **Emission Factor & Allocation Basis (`ASM-CU-007`):** **Cut-off (`100:0`)** headline allocation; **ICA 2026 Global Cathode (`3.63801 kg CO2e/kg`)** + transport (`0.1526 kg CO2e/kg`) = **`3.7906 kg CO2e/kg Cu`** → **`155.41 kg CO2e / 40 kWh LFP pack`** (upstream cathode + transport basis; downstream foil/wire fabrication excluded pending `GAP-CU-006`).
4. **EoL Recovery Benchmark (`SRC-CU-015`):** `90%` copper recovery target (Fraunhofer ISI LIB Roadmap 2023, p. 25, citing EU Battery Regulation 2023/1542; aligned with India BWM Rules 2022 FY27+ 90% battery recovery target).

