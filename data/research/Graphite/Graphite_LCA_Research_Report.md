# Graphite — India-Specific Automotive LCA Research & LCI Report (v2.0)

**Project:** Green Auto India (Challenge 2) — Team Belyy Prizrak  
**Material Assigned:** Graphite (`C`, Battery Anode Active Material — Natural & Synthetic Pathways)  
**Approved Prototype Scope:** 4-Wheeler EV — **EV Battery System ONLY** (Chassis Backbone & Tyre System = `NOT_APPLICABLE`; non-battery graphite & steelmaking electrodes = `EXCLUDED`)  
**Primary Deliverable Workbook:** [graphite_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Graphite/graphite_LCA_master.xlsx) (18-Sheet Standardized Schema, 12-Column Mandatory Record Format)  
**Lifecycle Assessment Classification:** **Cradle-to-gate + partial lifecycle assessment** (`B1–B7` = `NOT_QUANTIFIED — INSUFFICIENT_EVIDENCE`)  
**Reference Date:** 2026-12-13  

---

## 1. Executive Summary & Reporting Levels

- **Two Strictly Separate Sourcing Scenarios (Section 3.4):** Natural Graphite (**NG BAM**, primary sourcing scenario) and Synthetic Graphite (**SG BAM**, alternative sourcing scenario) are never combined into a single generic factor. The NG/SG blend ratio in the reference battery remains an **open evidence requirement** (`GAP-GPH-008`), not a guessed percentage.
- **Level 1 — Cradle-to-Gate (`GWP_CTG = A1 + A2 + A3 + A4 + A5`):**
  - **NG BAM (China Proxy, `SRC-GPH-007` + `A2` Ocean Container):** `9.616 (A1–A3) + 0.121 (A2 sea)` = **9.737 kg CO2e/kg NG BAM** (plus `0.0035 kg CO2/kg` `A4` Indian rail, reported separately).
  - **SG BAM (China Grid Proxy, `SRC-GPH-006` + `A2` Ocean Container):** `42.200 (A1–A3) + 0.121 (A2 sea)` = **42.321 kg CO2e/kg SG BAM** (vs `29.700 kg CO2e/kg` on US grid).
  - **Per kWh LFP Baseline (`1.222 kg` gross BAM/kWh at 10% cell scrap):** **11.90 kg CO2e/kWh** (NG pathway) vs **51.73 kg CO2e/kWh** (SG pathway); for the **38 kWh MG Windsor EV Exclusive** LFP pack (`304 kg`, aligned with `lithium_LCA_master.xlsx` & `aluminum_LCA_master.xlsx`): **452.2 kg CO2e/EV** (NG) vs **1,965.5 kg CO2e/EV** (SG).
- **Level 2 — Partial Lifecycle (`Cradle-to-gate + partial lifecycle assessment`):**
  - **Use Phase (`B1–B7`):** `NOT_QUANTIFIED — INSUFFICIENT_EVIDENCE` (`09_USE_PHASE`, never set to zero).
  - **End-of-Life (`C1–C4`, Cut-Off 100:0):** Hydrometallurgical + acid/thermal recovery (`C3`) = **1.900 kg CO2e/kg** (`Natarajan et al.` midpoint, `SRC-GPH-006`).
  - **Module D (Separate):** `UNAVAILABLE — NON-1:1 SUBSTITUTION` (`GAP-GPH-007`); no avoided-burden credit is subtracted from `A1–C4`.

---

## 2. Carbon Methodology & India-Specific Data Governance

- **CO2 vs. CO2e Separation:** `CEA v22.0` (`0.675 kg CO2/kWh` for FY 2025–26, `SRC-GPH-002`), `India GHG Program Rail` (`0.00996 kg CO2/t-km`, `SRC-GPH-003`), and `Road HDV >12 T` (`0.7375 kg CO2/km` = `0.04917 kg CO2/t-km` at 15 t, `SRC-GPH-004`) are **CO2-only** factors and are never silently relabelled as `kg CO2e`.
- **Indian Supply Chain (`SRC-GPH-001`, `SRC-GPH-005`):**
  - **Reserves & Mining (IBM IMYB 2022):** `8.56 Mt` reserves (`211.62 Mt` total resources as on 01.04.2020); `57,264 t` produced in FY 2021–22 (TN `63.2%`, Odisha `36.7%`). Domestic beneficiation (up to `96% F.C.` at TAMIN Sivagangai) serves industrial uses; **0 t** commercial battery-grade SPG (`≥99.95% C`) is produced domestically.
  - **Imports (FY 2021–22 P):** `54,047 t` natural graphite (HS 2504: China `41.0%`, Madagascar `38.6%`, Mozambique `16.1%`) + `75,657 t` artificial graphite (HS 3801: China `43.3%`, USA `9.4%`, Norway `6.3%`).
  - **Domestic SG Precursors & Emerging Anode Plants:** Himadri (`500 ktpa` coal tar distillation; `200 ktpa` LiB project), Epsilon (`30→100 ktpa` planned), HEG/TACC (`20 ktpa` initial SG anode plant), Goa Carbon (`308 ktpa` CPC), IOCL Paradip (`56 ktpa` needle coke).

---

## 3. Workbook Architecture (18 Sheets, 12 Mandatory Columns)

All 18 sheets (`00_README` through `17_CHANGE_LOG`) in [graphite_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Graphite/graphite_LCA_master.xlsx) enforce the non-negotiable 12-column schema (`Unique ID`, `Parameter name`, `Value`, `Unit`, `Geography`, `Data year`, `Lifecycle stage`, `Source ID`, `Source URL/document`, `Data quality status`, `Reviewer`, `Limitations`) and strict 7-value `Data quality status` enum (`VERIFIED_PRIMARY`, `VERIFIED_SECONDARY`, `PROXY_NON_INDIAN`, `ASSUMPTION_SCENARIO`, `DERIVED`, `UNAVAILABLE`, `REJECTED`).

---

## 4. Key Unresolved Data Gaps (`13_DATA_GAPS`)

1. `GAP-GPH-001`: Prototype battery chemistry (LFP vs NMC811) & kWh not frozen.
2. `GAP-GPH-002`: Indian gigafactory cell BOM & electrode scrap rate undisclosed.
3. `GAP-GPH-003`: Zero Indian facility-level LCI for battery-grade NG/SG BAM.
4. `GAP-GPH-004`: 8-digit HS import breakdown for battery-grade vs industrial graphite.
5. `GAP-GPH-005`: ReCiPe / EF 3.1 non-GWP midpoints unavailable without Ecoinvent 3.x.
6. `GAP-GPH-006`: Indian mine/flotation energy & water per tonne ore unpublished.
7. `GAP-GPH-007`: Indian hydrometallurgical graphite recycling LCI & 1:1 substitution parity.
8. `GAP-GPH-008`: Natural vs Synthetic graphite blend ratio in reference battery.
9. `GAP-GPH-009`: Use-phase battery losses & degradation (`B1–B7` = `NOT_QUANTIFIED — INSUFFICIENT_EVIDENCE`).
