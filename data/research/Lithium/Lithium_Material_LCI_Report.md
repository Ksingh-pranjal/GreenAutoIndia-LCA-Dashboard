# Lithium — Material-Level LCI Research & Validation Report

**Project:** Green Auto India — EV Prototype Environmental LCA Data System  
**Material Candidate:** Lithium (`Li`) and Lithium-Bearing Battery Chemicals  
**Target Component:** EV Battery System (chemistry and BOM pending project freeze)  
**Deliverable Workbook:** [Lithium_Material_LCI_Register.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Lithium/Lithium_Material_LCI_Register.xlsx)  
**Reference Date:** 2026-12-08  

---

## 1. Lithium's Relevance to the EV Battery

Lithium is the defining charge-carrier element in lithium-ion batteries (LIBs), which represent **87% of global lithium end-use** in 2024 according to the USGS Mineral Commodity Summaries 2025 (`SRC-LI-01`, p. 110). Within an EV battery, lithium is **not** used in elemental metallic form in current commercial LIBs; instead, it is incorporated into:
- **Cathode Active Material (CAM):** Lithium-transition-metal oxides or phosphates (e.g., LFP, NMC622, NMC811, NCA).
- **Electrolyte Salt:** Predominantly lithium hexafluorophosphate ($\text{LiPF}_6$) dissolved in organic carbonate solvents.

Per Argonne National Laboratory's BatPaC/GREET modeling (`SRC-LI-02`, pp. 8–10), lithium accounts for **0.071–0.072 t Li per tonne of cathode** (e.g., 0.381 t $\text{Li}_2\text{CO}_3$/t NMC622 cathode; 0.431 t $\text{LiOH}\cdot\text{H}_2\text{O}$/t NMC811 cathode), translating to **~0.09–0.11 kg Li/kWh** at the battery pack level. Because our EV prototype's battery chemistry and capacity (kWh) are **not yet frozen**, lithium quantity per vehicle remains **unresolved**.

---

## 2. Lithium Compounds and Their Applications

Elemental lithium ($\text{Li}$), lithium carbonate ($\text{Li}_2\text{CO}_3$), and lithium hydroxide monohydrate ($\text{LiOH}\cdot\text{H}_2\text{O}$) are **not interchangeable**:

| Compound | Formula | Li Mass Fraction | LCE Factor | Battery-Grade Purity | Primary Cathode / Cell Application |
|---|---|---|---|---|---|
| Elemental Lithium | $\text{Li}$ | 100.00% | 5.323 | $\ge 99.9\%$ | Reference basis; solid-state Li-metal anodes (future) |
| Lithium Carbonate | $\text{Li}_2\text{CO}_3$ | 18.79% | 1.000 | $\ge 99.5\%$ | LFP ($\text{LiFePO}_4$), NMC111, NMC532, NMC622; precursor to $\text{LiOH}\cdot\text{H}_2\text{O}$ & $\text{LiPF}_6$ |
| Lithium Hydroxide Monohydrate | $\text{LiOH}\cdot\text{H}_2\text{O}$ | 16.54% | 0.880 | $\ge 56.5\%$ LiOH assay ($\ge 99.0\%$ monohydrate) | High-nickel cathodes: NMC811, NMC90+, NCA (lower synthesis temp avoids cation mixing) |
| Lithium Hexafluorophosphate | $\text{LiPF}_6$ | 4.57% | 0.243 | $\ge 99.9\%$ ($\text{HF} \le 50\text{ ppm}$) | Standard conductive electrolyte salt across all commercial EV LIBs |

---

## 3. Global and Indian Supply-Chain Structure

### Global Supply Chain
Per USGS MCS 2025 (`SRC-LI-01`, pp. 110–111), global lithium mine production (excluding US) reached **~240,000 t Li** in 2024e (up from 204,000 t in 2023), led by **Australia (88,000 t)**, **Chile (49,000 t)**, **China (41,000 t)**, **Zimbabwe (22,000 t)**, and **Argentina (18,000 t)**. Upstream extraction is bifurcated into Australian hard-rock spodumene (largely refined in **China**) and South American continental brines (refined in Chile/Argentina).

### Indian Supply Chain (Verified Status)
India currently has **zero domestic primary lithium mining or primary chemical refining** and is **100% import-dependent** for primary lithium chemicals (`SRC-LI-05`):
- **Imports (Operational):** Under HS 28369100 ($\text{Li}_2\text{CO}_3$) and HS 28252000 ($\text{Li}_2\text{O}/\text{LiOH}$), India imported **1,025.03 t $\text{Li}_2\text{CO}_3$** and **1,119.78 t $\text{Li}_2\text{O}/\text{LiOH}$** in FY 2022–23 (`SRC-LI-05`), sourced from China, Chile, and European/US trading intermediaries.
- **Exploration Stage (Not Reserves/Production):**
  - *Salal-Haimana, Reasi (J&K):* GSI established **5.9 Mt ore** at **G3 inferred resource stage**; initial auctions were annulled due to insufficient bids, with re-exploration toward G2 (`SRC-LI-04`). **Must not be treated as economically recoverable reserves or active supply.**
  - *Katghora, Korba (Chhattisgarh):* Composite license auctioned under MMDR Act 2023 (`SRC-LI-04`).
  - *Marlagalla-Allapatna, Mandya (Karnataka):* AMD preliminary exploration (~1,600 t $\text{Li}_2\text{O}$ inferred).
- **Overseas Strategic Sourcing:** KABIL has acquired 5 brine exploration blocks in Catamarca, Argentina (with CAMYEN) and signed MOUs in Australia (`SRC-LI-04`).
- **Downstream Cell Gigafactories (Demand):** Exide Energy (6 GWh Phase 1, Bengaluru), Amara Raja (60 MWh CQP / 16 GWh announced, Telangana), and Ola Electric (Krishnagiri, TN) are commissioning or constructing cell lines that will rely on imported lithium precursors (`SRC-LI-10`).

---

## 4. Extraction and Refining Pathways

1. **Conventional Brine Extraction (Chile — Salar de Atacama):** Subsurface brine (~0.17% Li) is pumped to solar evaporation ponds for ~12 months to reach ~6% Li concentrate (co-producing KCl), then trucked 232 km to Antofagasta for boron/Mg removal and soda ash ($\text{Na}_2\text{CO}_3$) precipitation to $\text{Li}_2\text{CO}_3$. $\text{LiOH}\cdot\text{H}_2\text{O}$ is produced by reacting $\text{Li}_2\text{CO}_3$ with lime ($\text{CaO}$) (`SRC-LI-02`, Tables 1–3).
2. **Hard-Rock Spodumene Mining & Conversion (Australia $\rightarrow$ China):** Spodumene ore (0.8–0.9% $\text{Li}_2\text{O}$) is mined and concentrated via crushing/flotation to ~5–6% $\text{Li}_2\text{O}$ (4.5 t ore/t conc.), shipped to China, acid-roasted ($\text{H}_2\text{SO}_4$ 98%) with coal-fired kilns/steam, and precipitated using $\text{Na}_2\text{CO}_3$ (for $\text{Li}_2\text{CO}_3$) or $\text{NaOH}$ (for direct $\text{LiOH}\cdot\text{H}_2\text{O}$), yielding $\text{Na}_2\text{SO}_4$ by-product (`SRC-LI-02`, Tables 4–5).
3. **Direct Lithium Extraction (DLE — Geothermal/Oilfield Brines):** Emerging adsorption/ion-exchange + forward osmosis pathway modeled in GREET 2022 (`SRC-LI-03`, Table 3). Reduces land use and returns spent brine, but requires high electricity/membrane/reagent inputs (8,460 US ton brine/US ton $\text{Li}_2\text{CO}_3$; 13,739 US ton brine/US ton $\text{LiOH}$). Not commercially established in India.

---

## 5. Available LCI and Environmental Impact Datasets

From `SRC-LI-02` (Kelly et al. 2021, Table 6; GREET model, cradle-to-delivery-gate, 1 kg product):

| Product & Pathway | Geography | GWP100 (kg $\text{CO}_2\text{e}$/kg) | Energy Demand (MJ/kg) | Blue Water Consumption (L/kg) |
|---|---|---|---|---|
| $\text{Li}_2\text{CO}_3$ — Brine | Chile | 2.7 – 3.1 | 30.0 – 36.0 | 15.5 – 32.8 |
| $\text{LiOH}\cdot\text{H}_2\text{O}$ — Brine | Chile | 6.9 – 7.3 | 76.6 – 82.9 | 31.0 – 50.0 |
| $\text{Li}_2\text{CO}_3$ — Spodumene | AU $\rightarrow$ CN (coal heat) | 20.4 | 218.0 | 77.0 |
| $\text{LiOH}\cdot\text{H}_2\text{O}$ — Spodumene | AU $\rightarrow$ CN (coal heat) | 15.7 | 187.2 | 69.0 |

*Note:* Brine ranges reflect 4 co-product (potash) allocation methods; process-level allocation is recommended (`SRC-LI-02`, p. 10). Other midpoint indicators (AWARE water scarcity, mineral resource scarcity, human toxicity, ecotoxicity) are **not available** in GREET and require Ecoinvent 3.x + ReCiPe 2016 (`GAP-LI-05`).

---

## 6. Recycling and End-of-Life

- **Pyrometallurgical (>1,100 °C):** 0–10% Li recovery (Li lost to slag); ~15–35 MJ/kg cell (`SRC-LI-09`).
- **Hydrometallurgical (Leaching & Precipitation):** 80–95%+ Li recovery in modern/lab systems (60–70% older baseline); ~15–35 MJ/kg cell (80–88% embodied in reagents $\text{H}_2\text{SO}_4$, $\text{H}_2\text{O}_2$, $\text{NaOH}$, $\text{Na}_2\text{CO}_3$).
- **Direct Recycling:** Near 100% Li retention in regenerated cathode; ~3.5 MJ/kg cell; lab/pilot stage only (`SRC-LI-09`).
- **India Status:** MoEFCC *Battery Waste Management Rules, 2022* mandate progressive EV battery recovery targets of **70% (FY25), 80% (FY26), and 90% (FY27+)** and minimum recycled content up to 20% by FY31 (`SRC-LI-07`). Commercial Indian recyclers include **Lohum Cleantech** (25,000 MTPA recycling; 1,000 MTPA Li refinery inaugurated early 2025, claiming 90%+ Li recovery) and **Attero Recycling** (Roorkee, claiming >98% critical metal recovery at 99.9% purity) (`SRC-LI-11`). Facility-level Indian recycling LCI remains undisclosed (`GAP-LI-06`).

---

## 7. Recommended Datasets and Proxies

Because India has zero primary lithium production, **international proxies** are mandatory and must be explicitly labelled `PROXY_NON_INDIAN`:
- **If prototype uses LFP or NMC622 ($\text{Li}_2\text{CO}_3$):** Use Kelly et al. (2021) / GREET **Chile Brine** (2.7–3.1 kg $\text{CO}_2\text{e}$/kg) and **AU$\rightarrow$CN Spodumene** (20.4 kg $\text{CO}_2\text{e}$/kg) as lower/upper sensitivity bounds until procurement origin is known.
- **If prototype uses NMC811 ($\text{LiOH}\cdot\text{H}_2\text{O}$):** Use **Chile Brine** (6.9–7.3 kg $\text{CO}_2\text{e}$/kg) and **AU$\rightarrow$CN Spodumene** (15.7 kg $\text{CO}_2\text{e}$/kg) as sensitivity bounds.
- **EoL Recycling Proxy:** Use ANL EverBatt hydrometallurgical LCI adapted with Indian grid electricity until Indian facility BRSR/LCI data is obtained.

---

## 8. Unresolved Research Gaps

1. `GAP-LI-01` & `GAP-LI-02`: Prototype battery chemistry (LFP vs NMC) and pack kWh/BOM not frozen.
2. `GAP-LI-04`: Exact country-of-origin split for Indian imported lithium chemicals (China vs Chile vs intermediaries).
3. `GAP-LI-05`: ReCiPe midpoint indicators (toxicity, mineral scarcity, AWARE) unavailable without Ecoinvent 3.x.
4. `GAP-LI-06`: Facility-level energy/chemical/wastewater LCI for Indian hydrometallurgical recyclers (Lohum, Attero).

---

## 9. Declared Indian-Market Baseline Decisions (Subject to Project Sign-Off)

Based on Indian EV market structure and trade flows, the following prominent baselines are declared:

1. **Battery Chemistry (`GAP-LI-01`, `GAP-LI-02`): LFP ($\text{LiFePO}_4$) using $\text{Li}_2\text{CO}_3$ (`MAT-LI-002`)**
   - **Rationale:** LFP is the dominant chemistry in the Indian passenger 4W, 3W, and commercial EV market (adopted by Tata Motors and Mahindra) due to thermal stability (>45 °C tropical ambient heat), lower BOM cost, and longer cycle life. Inventory is anchored per **1 kg $\text{Li}_2\text{CO}_3$** and **1 kWh LFP** (typical Indian 4W EV pack reference: 30–45 kWh, pending prototype BOM freeze).
2. **Proxy & LCIA Scope (`GAP-LI-03`–`GAP-LI-05`): AU$\rightarrow$CN Spodumene Baseline (`IMP-LI-07`) + GREET Indicators**
   - **Rationale:** Because China supplies **~75–90%+ of India's imported Li-ion cells/cathodes**, AU$\rightarrow$CN Spodumene (`20.4 kg CO2e/kg Li2CO3`) is declared the baseline proxy, with **Chile Brine** (`2.7–3.1 kg CO2e/kg Li2CO3`, representing ~30.5% of India's direct $\text{Li}_2\text{CO}_3$ imports in 2024) as the lower-bound sensitivity. **GWP100, Energy Demand, and Blue Water** (GREET) are declared the baseline LCIA scope; ReCiPe midpoints are deferred unless Ecoinvent 3.x is licensed.
3. **EoL Allocation (`GAP-LI-07`): Cut-Off Approach (100:0 / Recycled Content Method)**
   - **Rationale:** Aligns with ISO 14040/14044, EU Battery Regulation, and India's *Battery Waste Management Rules, 2022* (EPR recycled-content mandates), avoiding unverified virgin-displacement credits while Indian hydrometallurgical Li recovery scales.
