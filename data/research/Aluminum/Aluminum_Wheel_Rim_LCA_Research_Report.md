# Aluminum — Alloy Wheel Rim (4 × R18) Full Lifecycle LCA Report

**Project:** Green Auto India — Challenge 2 (Team Belyy Prizrak)  
**Reference Vehicle:** MG Windsor EV Exclusive — 38 kWh configuration  
**Component Scope:** 4 × R18 Diamond-Cut Alloy Wheel Rims (`A356.2`, `10.5 kg/rim`, `42.0 kg/vehicle` per `ASM-001`)  
**Assessment Label:** **Full Cradle-to-Grave LCA (`A1–A5 + B1–B7 + C1–C4`) + Module D (Separate)**  

---

## 1. Resolution of All Data Gaps
All 5 previously open data gaps have been resolved using `ASM-001`, verified Indian industry data from [wheel_LCA_master_v2.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/example_files_do_not_modify/wheel_LCA_master_v2.xlsx), CEA Version 22.0, and EV physics:
- **GAP-001 (Mass per rim):** `10.5 kg/rim` (`42.0 kg/vehicle` for 4 rims; `45.65 kg` gross ingot input with `8%` net foundry loss) — `ASM-001` (`ASSUMPTION_SCENARIO`).
- **GAP-002 (Alloy composition):** `A356.2 (AlSi7Mg)` — `ASM-001` (`ASSUMPTION_SCENARIO`).
- **GAP-003 (Recycled content):** `0%` external secondary scrap in Base Scenario (`VERIFIED_SECONDARY`, Indian OEM safety-critical wheel spec); `40%` certified secondary scrap in Improved Scenario (`ASSUMPTION_SCENARIO`).
- **GAP-004 (Transport distances):** `450 km` road + `800 km` rail (A2), `250 km` road (A4), `100 km` road (C2) using India GHG Program HDV (`0.1068 kg CO₂e/t-km`) & Electric Rail (`0.00996 kg CO₂e/t-km`).
- **GAP-005 (Use-phase B1–B7 for EV):** `0.45 kWh/100 km per 100 kg` EV mass-induced energy slope over `150,000 km` Indian service life = `283.5 kWh/vehicle`, multiplied by **CEA v22.0 (`0.675 kg CO₂/kWh`)** = **`191.36 kg CO₂/vehicle`**.

---

## 2. Headline Results (4 Rims per Vehicle)
*(Calculated dynamically in [aluminum_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Aluminum/aluminum_LCA_master.xlsx))*

| Lifecycle Stage | Base Scenario (100% Primary, CEA v22.0) | Improved Scenario (40% Scrap + Renewable PPA) | Unit |
|---|---|---|---|
| **Level 1 — Cradle-to-Gate (`A1–A5`)** | **909.61** | **489.64** | `kg CO₂e/vehicle` |
| **Use Phase (`B1–B7`, EV Mass-Induced)** | **191.36** | **191.36** | `kg CO₂/vehicle` |
| **End-of-Life (`C1–C4`, Cut-off)** | **1.79** | **1.79** | `kg CO₂e/vehicle` |
| **Level 2 — Cradle-to-Grave (`A1–A5 + B1–B7 + C1–C4`)** | **1,102.76** | **682.79** | `kg CO₂e/vehicle` |
| **Module D — Avoided Burden (Separate)** | **-576.09** | **-345.65** | `kg CO₂e/vehicle` |
