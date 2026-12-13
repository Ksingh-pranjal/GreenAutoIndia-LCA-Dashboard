# Rubber & Tyre LCA Research Dataset & Report — Passenger 4W EV Rubber Tyre (India)
**Project:** Belyy Prizrak | Green Auto India | Challenge 2  
**Material:** Rubber (and Tyre Compounding / Reinforcement Materials)  
**Target Component:** **Rubber Tyre Only** (Wheel rim excluded — separate research branch)  
**Candidate Vehicle Class:** Passenger 4-Wheeler Electric Vehicle (EV) *(exact tyre dimensions, load index, and mass pending engineering confirmation — `GAP-RBR-001`)*  
**Methodology:** ISO 14040 / ISO 14044 Attributional LCA | **Date:** 2026-12-06 | **Dataset Version:** `v1.0` (`REVIEW_REQUIRED`)  
**Structured Workbook:** [rubber_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Rubber/rubber_LCA_master.xlsx)

---

## 1. Executive Summary — Rubber and Tyre Relevance to the EV Prototype

- **Scope & Component Boundary:** This dataset covers the **rubber tyre only** (excluding the wheel rim) for the Belyy Prizrak Passenger 4-Wheeler EV prototype. A pneumatic radial tyre is a multi-material engineered composite—not pure rubber—comprising natural rubber (NR), multiple synthetic rubbers (ESBR, SSBR, BR, IIR/BIIR), reinforcing fillers (carbon black, precipitated silica), steel cord/bead wire, textile cord (PET, Nylon 6/66), process oils, and vulcanisation/anti-degradant chemicals.
- **Indian Natural Rubber (NR) Supply Reality:** According to official Rubber Board of India / PIB disclosures (`SRC-RUBBER-2025`, `SRC-PIB-NR26`, `VERIFIED_OPENED`), India is the **6th largest producer** and **2nd largest consumer** of NR globally. Domestic NR production rose from **857,000 tonnes** (FY 2023–24) to **875,000 tonnes** (FY 2024–25) and **905,000 tonnes** (FY 2025–26), while consumption stood at **1,416,000 tonnes** (FY 2023–24), **1,410,000 tonnes** (FY 2024–25), and **1,427,000 tonnes** (FY 2025–26). This creates a structural deficit of **~522,000–559,000 tonnes/year**, bridged by imports (**492,682 tonnes** NR + **169,820 tonnes** compounded rubber in FY 2023–24). Crucially, India produces mostly **RSS** (**542,175 t** in FY24) but consumes mostly **Solid Block Rubber / ISNR-20 / TSR-20** (**684,010 t** consumed vs **190,920 t** produced in FY24).
- **Indian Synthetic Rubber (SR) & Feedstock Reality:** Per Department of Chemicals and Petrochemicals (DCPC) statistics (`SRC-DCPC-2023`, `VERIFIED_OPENED`), India has monitored installed capacities of **271.0 KTPA** for **SBR** (FY23 prod: **205.4 KT**, cons: **335.1 KT**, imports: **166,616 MT**), **100.0 KTPA** for **PBR/BR** (FY23 prod: **126.1 KT**, cons: **258.4 KT**, imports: **134,822 MT**), and **15.5 KTPA** for **NBR** (FY23 prod: **13.4 KT**). **Butyl/Halobutyl rubber (IIR/BIIR)** is produced by Reliance Sibur (Jamnagar, ~120 KTPA nominal, not in DCPC Table 8) alongside **64,839 MT** of imports (FY23). For feedstocks, India is largely self-sufficient in **1,3-Butadiene** (**552.0 KTPA** cap, **429.4 KT** prod, **8,803 MT** imports), but **import-dependent for Styrene monomer**.
- **Indian Auxiliary Materials & Tyre Manufacturing Benchmarks (`VERIFIED_OPENED`):**
  - **Carbon Black:** **PCBL Chemical Ltd** operates **880 KTPA** across 5 Indian plants with **122 MW** tail-gas co-generation (`SRC-PCBL-IR26`), reporting Scope 1+2 intensity of **2.05 tCO2e/MT** (FY 2025–26, Forvis Mazars assured; excludes upstream CBFS). **Birla Carbon** reports a 3rd-party verified global cradle-to-gate average of **2.77 kg CO2e/kg** (`SRC-BIRLA-LCA24`).
  - **Rubber Chemicals (Accelerators/Antioxidants):** **NOCIL Ltd** (Dahej & Navi Mumbai) reports Scope 1+2 intensity of **2.13 MTCO2e/MT** and energy intensity of **21.59 GJ/MT** in FY 2024–25 (`SRC-NOCIL-BRSR25`, TUV SUD assured).
  - **Tyre Manufacturing:** **JK Tyre & Industries Ltd** reports Scope 1+2 intensity of **0.5486 tCO2e/tonne finished product** (**548.6 kg CO2e/t**), energy intensity of **8.76 GJ/t** (**53.10% renewable**), and water intensity of **1.62 L/kg** in FY 2024–25 (`SRC-JK-BRSR25`, BSI India assured).
- **Readiness Gate:** Defensible component-level EV tyre LCA calculation cannot proceed until (1) exact prototype 4W EV tyre size, mass (kg), and XL/HL spec are confirmed (`GAP-RBR-001`), (2) an EV-specific compound BOM is locked (`GAP-RBR-002`), and (3) Indian primary LCIs or approved proxies for NR, ESBR/SSBR, PBR, IIR, silica, and cords are selected (`GAP-RBR-003` to `GAP-RBR-009`).

---

## 2. Tyre Applicability and Specifications

Based on the declared **Passenger 4-Wheeler EV** vehicle scope (consistent with the chassis backbone branch), candidate tyre classifications are documented in `1_Tyre_Applicability_Specs` of [rubber_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Rubber/rubber_LCA_master.xlsx):

| Spec ID | Tyre Category | AIS-142 Class | Construction | Mandatory / Voluntary Indian Standards | EV Prototype Applicability | Source ID |
|---|---|---|---|---|---|---|
| `TYR-SPEC-001` | Passenger Car Radial (PCR) — Standard | `C1` | Radial, Tubeless | **IS 15633** (BIS QCO mandatory); **AIS-142:2019** Stage 2 (CMVR Rule 95); BEE Star Rating (Voluntary) | Baseline C1 candidate | `SRC-PIB-AIS142` |
| `TYR-SPEC-002` | Passenger Car Radial (PCR) — EV / XL / HL | `C1` (`XL` / `HL`) | Radial, Tubeless | **IS 15633** + **AIS-142:2019** Stage 2 + ETRTO `XL`/`HL` load rating | **Preferred EV candidate** (handles +200–500 kg battery mass, lower RRC, instant torque) | `SRC-PIB-AIS142`; `SRC-CONTI-HL` |
| `TYR-SPEC-003` | Light Truck / Heavy SUV Tyre | `C2` | Radial, Tubeless | **IS 15636** / **AIS-142:2019** Stage 2 | Applicable only if prototype exceeds C1 GVWR | `SRC-PIB-AIS142` |
| `TYR-SPEC-004` | Two-Wheeler / Three-Wheeler Tyre | `2W` / `3W` | Bias / Radial | **IS 15627** (BIS mandatory) | **Excluded** from 4W EV scope | `SRC-BIS-TYRE` |
| `TYR-SPEC-005` | Truck & Bus Radial / Bias (`TBR`/`TBB`) | `C3` | Radial / Bias | **IS 15636** / **AIS-142:2019** Stage 2 | **Excluded** (uses ~27% NR vs ~14% SR, opposite of PCR) | `SRC-WBCSD-TIP` |

- **Indian Regulatory Baseline (`SRC-PIB-AIS142`, `VERIFIED_OPENED`):** MoRTH notification dated 28 June 2022 (amending Rule 95 of CMVR 1989) mandates **AIS-142:2019** Stage 2 limits for **Rolling Resistance**, **Wet Grip**, and **Rolling Sound Emissions** for **C1, C2, and C3** tyres, aligning India with UNECE regulations.
- **Open Engineering Decision (`GAP-RBR-001`):** Exact tyre dimension (e.g., `205/55 R16`, `215/60 R17`), load index (`XL`/`HL`), and total tyre mass (kg) are **UNAVAILABLE** and must be confirmed by the prototype engineering team.

---

## 3. Tyre Construction and Material Composition

A **C1 Passenger Car Radial (PCR)** tubeless tyre consists of seven primary structural/compound zones: **Tread**, **Sidewall**, **Inner Liner**, **Carcass Ply**, **Steel Belts (Breaker Plies)**, **Bead Core**, and **Apex (Bead Filler)**. Because a verified Indian EV-specific BOM is unavailable (`GAP-RBR-002`), the table below documents international PCR industry composition ranges (`SRC-WBCSD-TIP`, `PROXY_NON_INDIAN`) mapped to Indian supply reality (`2_Tyre_Construction_Composition`):

| Material | Category | Tyre Location | Technical Function | Candidate Grades / Types | PCR Composition (% wt) | Indian Availability | Source ID |
|---|---|---|---|---|---|---|---|
| **Synthetic Rubber** | Elastomer | Tread, Sidewall, Inner Liner | Wet grip, abrasion resistance, low RRC (SSBR), air retention (BIIR) | ESBR, SSBR, High-cis BR, Halobutyl (BIIR/CIIR) | **24% – 27%** | Partial domestic (ESBR, PBR, IIR); SSBR & specialty grades imported | `SRC-WBCSD-TIP`; `SRC-DCPC-2023` |
| **Natural Rubber** | Elastomer | Carcass, Belt skim, Bead/Apex, Sidewall, Tread | Tensile strength, tear resistance, low heat build-up, tack | ISNR-20 / TSR-20, RSS-4 | **14% – 19%** | ~60–64% domestic overall; ISNR-20 heavily imported | `SRC-WBCSD-TIP`; `SRC-RUBBER-2025` |
| **Carbon Black & Precipitated Silica** | Reinforcing Fillers | Tread, Sidewall, Carcass, Inner Liner, Apex | Tensile reinforcement, wear resistance, UV protection; HDS silica cuts RRC | CB: N110, N220, N330, N550, N660, N772; Silica: HDS | **23% – 28%** (combined; EV shifts toward higher HDS silica) | CB strong domestic (PCBL, Birla); Silica domestic (Madhu, Tata) + HDS imports | `SRC-WBCSD-TIP`; `SRC-PCBL-IR26` |
| **Steel Cord & Bead Wire** | Metal Reinforcement | Steel Belts, Bead Core | Dimensional stability, puncture resistance, rim seating | High-carbon brass-plated steel cord & bead wire | **12% – 15%** | Domestic (Bekaert 100 KTPA, Rajratan 90→120 KTPA, Tata Steel Wire) | `SRC-WBCSD-TIP`; `SRC-BEKAERT`; `SRC-RAJRATAN` |
| **Textile Cord** | Textile Reinforcement | Carcass Plies, Cap Ply | Carcass strength, high-speed stability | PET (HMLS), Nylon 6 / Nylon 66, Rayon | **4% – 5%** | Domestic (SRF 61.2 KTPA TCF, Century Enka) | `SRC-WBCSD-TIP`; `SRC-SRF-TCF` |
| **Process Oils, Resins, Vulcanisation & Additives** | Chemicals & Plasticisers | All compounds | Viscosity/dispersion (TDAE), crosslinking (S, ZnO, CBS/TBBS), anti-aging (6PPD, TMQ), silane coupling (TESPT) | TDAE/MES oil, Insoluble S, ZnO, Stearic Acid, CBS, TBBS, 6PPD, TMQ | **10% – 17%** | Domestic (NOCIL, IOCL/RIL S, Apar/Raj Petro oils); silane partially imported | `SRC-WBCSD-TIP`; `SRC-NOCIL-BRSR25` |

> **EV Composition Note:** EV tyres typically increase **HDS silica + silane** and **functionalised SSBR** in the tread (to lower rolling resistance while preserving wet grip) and may include internal polyurethane acoustic foam, though exact Indian EV mass fractions remain `UNAVAILABLE` (`GAP-RBR-002`).

---

## 4. Indian Natural Rubber Industry and Supply Structure

- **Global Rank & Institutional Framework (`SRC-PIB-NR26`, `VERIFIED_OPENED`):** India is the **6th largest producer** and **2nd largest consumer** of NR globally. The **Rubber Board of India** (headquartered in Kottayam, Kerala; under Ministry of Commerce & Industry) coordinates **2,641 Rubber Producer Societies (RPS)**, **375 Group Processing Centres (GPCs)**, **113 Self-Help Groups**, **73 Tapping Groups**, and **17 trading/processing companies**, alongside digital platforms (`mRube`, `INR Konnect`, and `BSNR` for EUDR geolocation traceability).
- **Producing Regions:** **Kerala** remains the largest producing state (with Kottayam as the national RSS-4 price benchmark), supported by **Kanyakumari (Tamil Nadu)** and **Karnataka**. Under the **KERA project**, 30,000 ha are targeted for replanting in Kerala, while **200,000 ha (2 lakh ha)** are being expanded across **North-East India** (Tripura, Assam, Meghalaya, Nagaland, Mizoram, Arunachal Pradesh, Manipur, West Bengal) with tyre-industry and DoNER funding (`SRC-PIB-NR26`).
- **Tyre Sector Share:** The automotive tyre sector consumes roughly **65%–70%** of India's total natural rubber (`SRC-RUBBER-2025`, `SRC-DCPC-2023` context).

---

## 5. Domestic Natural Rubber Production and Availability

Verified Rubber Board of India figures (`SRC-RUBBER-2025`, Tables 1 & 2, p. 4; `SRC-PIB-NR26`, `VERIFIED_OPENED`):

| Natural Rubber Grade | Form | Production FY 2023–24 (tonnes) | Consumption FY 2023–24 (tonnes) | Deficit FY 2023–24 (tonnes) | Tyre Manufacturing Relevance |
|---|---|---|---|---|---|
| **Ribbed Smoked Sheet (RSS-3, RSS-4, RSS-5)** | Dry Sheet | **542,175** (63.3% of prod) | **589,345** | 47,170 | Secondary in automated radial plants; RSS-4 is benchmark price; NE RSS increasingly shipped to Kerala |
| **Solid Block Rubber (ISNR-20 / TSR-20)** | Technically Specified Block | **190,920** (22.3% of prod) | **684,010** (48.3% of cons) | **493,090** | **Primary tyre-grade NR** for PCR & TBR radial tyres |
| **Latex Concentrates (60% DRC)** | Centrifuged Liquid | **101,895** | **108,405** | 6,510 | Primarily non-tyre (gloves, dipped goods); minor RFL cord-dipping |
| **Others** | Crepe, Skim, etc. | **22,010** | **34,240** | 12,230 | Minor compounding |
| **Total NR (FY 2023–24)** | All Grades | **857,000** | **1,416,000** | **559,000** | Deficit = **39.5%** of consumption |
| **Total NR (FY 2024–25)** | All Grades | **875,000** | **1,410,000** | **535,000** | Deficit = **37.9%** of consumption (`SRC-PIB-NR26`) |
| **Total NR (FY 2025–26)** | All Grades | **905,000** | **1,427,000** | **522,000** | Deficit = **36.6%** of consumption (`SRC-PIB-NR26`) |

- **Productivity Constraint:** Indian NR yield declined from **1,879 kg/ha** (2006–07) to **1,485 kg/ha** (2023–24) due to ageing plantations and extended monsoon tapping losses (`SRC-RUBBER-2025`, p. 5).

---

## 6. Imported Natural Rubber Dependency

- **Import Volume (`SRC-RUBBER-2025`, `VERIFIED_OPENED`):** India imported **492,682 tonnes** of natural rubber and **169,820 tonnes** of compounded rubber in **FY 2023–24** (vs **4,199 tonnes** exported; closing stock **372,085 tonnes**). During Apr–Sep 2024, NR imports reached **318,042 tonnes** (up from 254,487 tonnes in Apr–Sep 2023).
- **Grade-Specific Mismatch:** While India is ~92% self-sufficient in RSS, it faces a **72.1% deficit in Solid Block Rubber (ISNR-20 / TSR-20)** (`493,090 t` deficit out of `684,010 t` consumed in FY24). Thus, **Indian radial tyre manufacturing is structurally dependent on imported TSR-20** (primarily from ASEAN origins—Thailand, Indonesia, Malaysia, Vietnam—and Ivory Coast; exact DGCIS country-wise HS 4001 split pending in `GAP-RBR-004`).

---

## 7. Indian Synthetic Rubber Industry and Supply Structure

Domestic synthetic rubber capacity and production are concentrated in three major industrial hubs (`7_Synthetic_Rubber_Producers`, `SRC-DCPC-2023`, `SRC-SANSAD-AU164`):

| Producer | Facility Location | Synthetic Rubber Type | Installed Capacity (KTPA) | DCPC / Reported Context |
|---|---|---|---|---|
| **Indian Synthetic Rubber Pvt Ltd (ISRPL — IOCL/TSRC JV)** | Panipat, Haryana | **ESBR** (1502, 1712, etc.) | ~120 (part of 271 KTPA DCPC SBR total) | Integrated with IOCL Panipat naphtha cracker for Butadiene |
| **Reliance Industries Ltd (RIL)** | Hazira, Gujarat | **SBR** & **PBR (BR)** | ~150 SBR + ~115 PBR nominal (DCPC tracks 271 SBR / 100 PBR) | Integrated with RIL Hazira cracker |
| **Reliance Sibur Elastomers Pvt Ltd** | Jamnagar, Gujarat | **Butyl (IIR) & Halobutyl (BIIR)** | ~120 (untracked in DCPC Table 8) | Exports **33,883 MT** (FY23) while India imports specialty IIR/BIIR |
| **Apcotex Industries Ltd** | Valia (GJ) & Taloja (MH) | **NBR** & SBR/XNBR Latexes | **15.5** (NBR in DCPC Table 8) | Primarily non-tyre industrial rubber & paper/carpet latexes |

---

## 8. Synthetic Rubber Production Pathways

Synthetic rubbers are petrochemical elastomers with distinct monomer feedstocks and polymerisation routes (`6_Synthetic_Rubber_Types`, `8_Synthetic_Rubber_Feedstocks`):

1. **ESBR (Emulsion SBR):** ~75% 1,3-Butadiene + ~25% Styrene monomer → emulsion polymerisation in water with soap/emulsifier and redox/peroxide initiators → coagulation (acid/brine) → crumb washing → drying → baling.
2. **SSBR (Solution SBR):** 1,3-Butadiene + Styrene in hydrocarbon solvent (hexane/cyclohexane) with alkyl-lithium anionic initiator → allows precise microstructure/vinyl control & chain-end functionalisation for **low-rolling-resistance EV silica treads** → steam stripping → drying.
3. **PBR / BR (High-cis Polybutadiene):** 1,3-Butadiene in hydrocarbon solvent using Ziegler-Natta (Nd, Ni, Co, Ti) catalysts → steam stripping → drying → baling.
4. **Butyl (IIR) & Halobutyl (BIIR/CIIR):** Isobutylene (~98%) + Isoprene (~2%) via **cryogenic cationic polymerisation (-90°C to -100°C)** in methyl chloride diluent (high refrigeration electricity demand); halobutyl adds post-polymerisation bromination or chlorination for tubeless inner-liner cure compatibility.

- **Feedstock Reality (`SRC-DCPC-2023`, Table 8, 10, 25, `VERIFIED_OPENED`):**
  - **1,3-Butadiene:** Installed capacity **552.0 KTPA**; FY 2022–23 production **429.4 KT** (77.8% util.), consumption **316.9 KT**, imports only **8,803 MT** (Saudi Arabia 6,759 MT, Singapore 1,971 MT). **Domestically self-sufficient.**
  - **Styrene Monomer:** **No major domestic monomer capacity**; India is **import-dependent** for styrene used in domestic ESBR (`GAP-RBR-006`).
  - **Isobutylene:** Captive C4 stream at RIL Jamnagar; negligible merchant imports (**13 MT** in FY23).

---

## 9. Domestic and Imported Synthetic Rubber Availability

Verified DCPC official data for **FY 2022–23** (`SRC-DCPC-2023`, Tables 8, 10, 24, 25, pp. 144–148, 181–184, 198–199, `VERIFIED_OPENED`):

| Polymer | Installed Cap (KTPA) | Domestic Prod (KT) | Cap. Util (%) | Apparent Cons (KT) | Exports (MT) | Imports (MT) | Import Value (₹ Cr) | Top Import Origins (MT, FY 2022–23) |
|---|---|---|---|---|---|---|---|---|
| **SBR** | **271.0** | **205.4** | 75.8% | **335.1** | 73,726 | **166,616** | 2,873.01 | S. Korea (48,726), Poland (33,580), China (12,623), Singapore (9,341), Thailand (8,916) |
| **PBR (BR)** | **100.0** | **126.1** | 126.1% | **258.4** | 5,112 | **134,822** | 2,336.41 | S. Korea (37,062), Saudi Arabia (20,620), Russia (14,340), Germany (14,285), UAE (12,923) |
| **Butyl (IIR)** | *Not in DCPC T8* | *Not in DCPC T8* | — | **47.9** | 33,883 | **64,839** | 1,539.52 | Singapore (40,329), China (5,882), UK (3,614), Russia (3,397), Japan (3,173) |
| **NBR** | **15.5** | **13.4** | 86.2% | **51.7** | 16,193 | **46,436** | 1,080.43 | S. Korea (20,660), China (6,434), Japan (5,142), Taiwan (4,165), Thailand (2,515) |

---

## 10. Carbon Black Supply and Production

- **Production Route:** **Furnace Black Process** — partial combustion and thermal cracking of aromatic hydrocarbon **Carbon Black Feedstock (CBFS)** (FCC decant oil / coal tar distillate) in refractory reactors at 1,400–1,800°C, followed by water quench, baghouse collection, wet pelletising, and rotary drying. Tail gas (containing CO, H₂, CH₄) is combusted in **waste-heat boilers for co-generation of steam and electricity**.
- **Tyre Grades:** Hard/tread grades (**N110, N220, N330**) and soft/carcass/sidewall grades (**N550, N660, N772**).
- **PCBL Chemical Ltd (`SRC-PCBL-IR26`, pp. 105–106, 324–327, `VERIFIED_OPENED`, Forvis Mazars assured):**
  - **FY 2025–26 Indian Capacity (880 KTPA total, 122 MW cogen):** **Mundra, GJ** (245 KTPA, 32 MW), **Chennai, TN** (237 KTPA, 24 MW), **Durgapur, WB** (163 KTPA, 30 MW), **Palej, GJ** (142 KTPA, 19 MW), **Kochi, KL** (93 KTPA, 17 MW).
  - **FY 2025–26 Output & Energy:** Carbon black sales **618,956 MT** (+ **69,635 MT** specialty black); Co-gen power **839 MU** (**511 MU** exported to grid, **411,499 MWh** credited as **292,165 tCO2e** grid offset); Energy intensity (incl. feedstock fuel): **75.30 GJ/MT**; Water intensity: **6.54 KL/MT**.
  - **Scope 1 + 2 Intensity:** **2.05 tCO2e/MT** (FY 2025–26; Scope 1: **1,013,362.39 tCO2e**, Scope 2: **1,011.51 tCO2e**), vs **1.91 tCO2e/MT** (FY 2024–25). *Note: Excludes upstream CBFS refining.*
- **Birla Carbon (`SRC-BIRLA-LCA24`, p. 1, `VERIFIED_OPENED`):** Production-weighted global cradle-to-gate LCA (ISO 14040/14044, energy allocation, 3rd-party verified) = **2.77 kg CO2e/kg carbon black** (FY 2024).
- **DCPC Trade (`SRC-DCPC-2023`, Tables 3, 17, 19, 20):** Monitored capacity **696.0 KTPA**, prod **447.0 KT** (FY23); Imports **126,675 MT** (Turkey 24,929 MT, China 20,824 MT, UAE 19,146 MT, Korea 16,541 MT, Russia 13,218 MT); Exports **212,294 MT**.

---

## 11. Silica Supply and Production

- **Tyre Role:** Precipitated silica—particularly **Highly Dispersible Silica (HDS)** paired with bifunctional organosilane (**TESPT**) coupling agents—replaces part of carbon black in PCR/EV treads to reduce hysteresis (rolling resistance) while maintaining wet grip.
- **Indian Supply (`10_Silica_Supply`):**
  - **Madhu Silica Pvt Ltd (Bhavnagar, GJ):** ~270–295 KTPA precipitated silica across 50+ grades (`SRC-SILICA-WEB`).
  - **Tata Chemicals Ltd (Cuddalore, TN):** **13.8 KTPA** existing precipitated silica, with board-approved **50 KTPA HDS expansion** specifically targeting green/EV tyres (`SRC-TATA-SILICA`).
  - **Evonik (Ultrasil):** Imported/distributed specialty HDS grades.
- **Process & GHG Range:** Sodium silicate (quartz sand + soda ash fusion) + sulphuric acid precipitation → filtration → washing → spray/rotary drying. Literature cradle-to-gate range is **1.5–7.3 kg CO2e/kg** (`SRC-LCA-SILICA`, `PROXY_NON_INDIAN`); Indian plant-level LCI is `UNAVAILABLE` (`GAP-RBR-007`).

---

## 12. Process Oils and Chemical Additives

- **Process Oils:** **TDAE** (Treated Distillate Aromatic Extract), **MES** (Mild Extraction Solvate), and Naphthenic oils (supplied domestically by Apar Industries, Raj Petro, Savita Oil, IOCL/BPCL + imports) replace high-PAH DAE oils to meet EU REACH / global standards. Indian refinery-specific TDAE LCI is `UNAVAILABLE` (`GAP-RBR-008`).
- **Vulcanisation Chemicals & Anti-degradants — NOCIL Ltd (`SRC-NOCIL-BRSR25`, pp. 159–163, `VERIFIED_OPENED`, TUV SUD assured):**
  - **Products:** Accelerators (**CBS, TBBS, MBTS, DPG**) and Antioxidants/Antiozonants (**6PPD, TMQ**) manufactured at **Navi Mumbai (MH)** and **Dahej (GJ)**.
  - **FY 2024–25 Verified Metrics:** Scope 1: **126,093.38 tCO2e**; Scope 2: **24,583.03 tCO2e**; **Scope 1+2 Physical Intensity: 2.13 MTCO2e/MT** (FY24: 2.08); **Energy Intensity: 21.59 GJ/MT** (FY24: 20.98); **Water Intensity: 8.21 KL/MT** (FY24: 8.49).
- **Insoluble Sulphur & Activators:** Domestic refinery sulphur (IOCL, RIL) and specialty insoluble sulphur (OCCL); Zinc Oxide (ZnO) and Stearic Acid (`GAP-RBR-008`).

---

## 13. Reinforcement Material Supply

- **Steel Tyre Cord (Belts):** **Bekaert Industries Pvt Ltd** (Ranjangaon, Pune, MH) operates **100,000 TPA** capacity (`SRC-BEKAERT`). Route: high-carbon wire rod (BF-BOF ~2.0–2.4 kgCO2e/kg or EAF ~0.36–0.6 kgCO2e/kg; Indian steel avg 2.54 tCO2/tcs) → patenting → cold drawing → brass plating → stranding.
- **Tyre Bead Wire:** **Rajratan Global Wire Ltd** operates **60,000 TPA** bead wire at Pithampur (MP) and **30,000 TPA expanding to 60,000 TPA** at Chennai (TN) (`SRC-RAJRATAN`).
- **Textile Tyre Cord Fabric (Carcass & Cap Ply):** **SRF Limited** operates **61,200 TPA** of dipped Tyre Cord Fabrics across **Manali, TN** (31,200 TPA Nylon 6), **Malanpur, MP** (14,400 TPA), and **Gummidipoondi, TN** (15,600 TPA Polyester) (`SRC-SRF-TCF`). Nylon 6 resin proxy: **7.0–9.5 kg CO2e/kg** (`SRC-PLASTICSEU`, `GAP-RBR-009`).

---

## 14. Complete Tyre Manufacturing Process

The 13 manufacturing stages (`13_Tyre_Mfg_Process_Stages`) convert raw elastomers, fillers, chemicals, and cords into a cured pneumatic radial tyre:
1. **Raw material receipt & QC** → 2–4. **Multi-stage internal mixing (Banbury) & two-roll milling** (masterbatch + final productive mix with sulphur/accelerators) → 5. **Extrusion** (tread, sidewall, apex) → 6. **Calendering** (rubber skim-coating of steel belts & textile carcass) → 7–8. **Bead winding & component cutting** → 9–10. **2-stage radial tyre building** (green tyre) → 11. **Vulcanisation / curing press** (150–180°C steam/N₂ bladder — **dominant thermal energy stage**) → 12–13. **Trimming, uniformity/X-ray inspection & finishing**.

**Verified Indian Tyre Manufacturing Inventory (`14_Process_Stage_Inventory`):**
- **JK Tyre & Industries Ltd (`SRC-JK-BRSR25`, pp. 195–199, `VERIFIED_OPENED`, BSI India assured):**
  - **FY 2024–25:** Total Energy **2,993,876 GJ** (**53.10% renewable**, biomass + RE electricity); **Energy Intensity: 8.76 GJ/tonne finished product** (FY24: 8.30 GJ/t); **Water Intensity: 1.62 L/kg** (FY24: 1.57 L/kg); **Scope 1: 99,676.10 tCO2e**; **Scope 2: 87,847.55 tCO2e**; **Scope 1+2 Physical Intensity: 0.5486 tCO2e/tonne** (FY24: 0.6590 tCO2e/t); **Scope 3 Intensity: 0.40 tCO2e/tonne** (FY24: 0.189 tCO2e/t).
- **Apollo Tyres, MRF, CEAT (`SRC-APOLLO-WEB`, `SRC-MRF-WEB`, `SRC-CEAT-WEB`):** Turnover-based and absolute Scope 1/2 figures located via search (`SOURCE_FOUND_VALUE_UNCHECKED`), pending full BRSR PDF download for physical per-tonne intensities (`GAP-RBR-010`).

---

## 15. Domestic and Imported Material Supply Pathway Comparison

Nine distinct supply pathways (`20_Supply_Pathways`) are structured so the future LCA engine can model hybrid Indian tyres without mislabelling imported inputs as domestic:
- **PWY-001 (Domestic NR):** Kerala / NE India → Indian tyre plant (~60–64% of total NR demand; strong in RSS, constrained in ISNR-20).
- **PWY-002 (Imported NR):** ASEAN (Thailand/Indonesia/Malaysia/Vietnam) → Indian port → tyre plant (~36–40% of NR, **72% of ISNR-20/TSR-20**).
- **PWY-003 (Domestic SR):** ISRPL Panipat (ESBR) / RIL Hazira (SBR, PBR) / Jamnagar (IIR) → tyre plant (covers ~61% SBR, ~49% PBR).
- **PWY-004 (Imported SR):** S. Korea, Poland, China, Singapore, Thailand, Saudi Arabia, Russia, Germany → Indian ports → tyre plant (essential for **SSBR**, excess PBR, specialty IIR/BIIR).
- **PWY-005 (Domestic Feedstocks → Domestic SR):** Valid for **PBR & Butyl** (domestic Butadiene & Isobutylene), **NOT** fully domestic for **SBR** (Styrene monomer imported).
- **PWY-006 (Imported Intermediates / Compounded Rubber → Domestic Processing):** Imported Styrene → domestic ESBR; or imported compounded rubber (**169,820 t** in FY24).
- **PWY-007 (Domestic Auxiliaries):** PCBL/Birla CB, Madhu/Tata Silica, NOCIL chemicals, Bekaert/Rajratan steel, SRF textile cord.
- **PWY-008 (Imported Auxiliaries):** **126,675 MT** Carbon Black (Turkey, China, UAE, Korea, Russia) + specialty HDS silica & silane coupling agents.
- **PWY-009 (Imported Finished Tyre):** Restricted by BIS IS 15633 QCO; niche OEM EV fitments only.

---

## 16. Energy and Emission Data

- **Indian Grid Electricity (`SRC-CEA-V22`, `VERIFIED_OPENED`):** CEA CO₂ Baseline Database Version 22.0 Weighted Average Grid Emission Rate (Incl. RES & Captive, excl. imports): **0.7289 tCO2/MWh** (FY 2023–24), **0.7121 tCO2/MWh** (FY 2024–25), **0.6780 tCO2/MWh** (FY 2025–26).
- **Gate-to-Gate Verified Indian Benchmarks:** Tyre Mfg (JK Tyre: **0.5486 tCO2e/t**, **8.76 GJ/t**); Carbon Black (PCBL: **2.05 tCO2e/t**, **75.30 GJ/t** incl. feedstock); Rubber Chemicals (NOCIL: **2.13 tCO2e/t**, **21.59 GJ/t**).
- **Non-GHG Indicators:** Water intensity verified for JK Tyre (**1.62 L/kg**), PCBL (**6.54 KL/MT**), and NOCIL (**8.21 KL/MT**); stack air emissions (NOx 372.7 MT, SOx 1,175.3 MT, PM 465.3 MT) verified for PCBL (`SRC-PCBL-IR26`, p. 326). Full impact categories (acidification, eutrophication, toxicity, land use) require underlying LCI inventory (`GAP-RBR-003` to `GAP-RBR-009`).

---

## 17. Transportation

Recorded in `17_Transportation`:
- **Emission Factors:**
  - **International Container Ship (`SRC-DEFRA-2024`, `VERIFIED_OPENED`):** **0.01612 kg CO2e/tonne.km** (Average; 8000+ TEU: 0.01265; 2000–2999 TEU: 0.02025).
  - **Road HGV Diesel (`SRC-DEFRA-2024`, `VERIFIED_OPENED`, `PROXY_NON_INDIAN`):** **0.09346 kg CO2e/tonne.km** (All artics avg laden); **India GHG Program HDV (`SRC-IGHGP`):** ~**0.105–0.140 kg CO2e/tonne.km** (`~0.738 kg CO2/km`).
  - **Indian Rail Freight (`SRC-IGHGP`, `INDIAN_SECONDARY`):** **0.00996 kg CO2/tonne.km** (DEFRA UK rail proxy: 0.02779 kg CO2e/tonne.km).
- **Key Corridors:** Kerala/Agartala → Mainland tyre plants (TN, GJ, MH, RJ); Panipat/Hazira/Jamnagar → tyre plants; ASEAN/East Asia/Europe ports → Chennai/Kochi/Nhava Sheva/Mundra ports. Actual plant-pair distances remain `UNAVAILABLE` until OEM supplier locations are fixed.

---

## 18. Tyre Use-Phase Considerations

Preserved in `18_Use_Phase_Data` as an **OPTIONAL_EXTENSION** (excluded from current cradle-to-gate manufacturing scope):
- **Rolling Resistance & Efficiency:** Governed by **AIS-142:2019** Stage 2 limits (`SRC-PIB-AIS142`) and voluntary **BEE Star Rating (1–5 Stars)**. Lower RRC reduces EV kWh/km energy loss.
- **EV-Specific Wear:** Aftermarket studies report **+20% to +50% faster tyre wear** on EVs vs ICE equivalents due to +200–500 kg battery mass, instant torque, and regenerative braking (`SRC-EV-WEAR-LIT`), increasing replacement frequency and **Tyre & Road Wear Particles (TRWP)**.
- **Boundary Rule:** Do **not** assign vehicle traction electricity or unverified replacement multipliers to the tyre without an approved functional unit (e.g., per vehicle-km) and Indian EV fleet wear data (`GAP-RBR-011`).

---

## 19. Recycling and End of Life

Governed in India by the **Hazardous and Other Wastes (Management and Transboundary Movement) Amendment Rules, 2022** (`SRC-CPCB-EPR22`, `VERIFIED_OPENED`), administered via `eprtyres.cpcb.gov.in`:
- **EPR Obligation:** Phased up to **100%** using the **(Y-2) formula** (current-year obligation equals 100% of tyre weight produced/imported two years prior).
- **Retreading (`EOL-001`):** Issues a **1-year EPR deferral certificate** (life extension, not final recycling); common in C3 TBR, rare in C1 PCR/EV tyres.
- **Five Schedule IX Recognised End-Products (`EOL-002` to `EOL-005`):**
  1. **Reclaimed Rubber** (devulcanised; lower mechanical properties — not 1:1 virgin NR/SR substitute).
  2. **Crumb Rubber** (mechanical grinding; sports/moulded goods).
  3. **Crumb Rubber Modified Bitumen (CRMB)** (road asphalt).
  4. **Recovered Carbon Black (rCB)** (upgraded pyrolysis char; partial semi-reinforcing N550/N660/N772 substitute — cannot 1:1 replace N110/N220 without upgrading).
  5. **Pyrolysis Oil & Char** (thermal decomposition; TPO used as industrial fuel or circular CBFS by PCBL; strict SPCB CTO & emission norms).
- **Allocation:** Cut-off (0 burden/credit) vs Avoided-Burden (requires verified substitution ratios) are kept strictly separate. Actual CPCB portal pathway shares (%) remain `UNAVAILABLE` (`GAP-RBR-012`).

---

## 20. Indian Availability and Import Analysis

Summary of verified Indian import dependencies (explicitly defined per material):
- **Natural Rubber (Total, FY 2023–24):** Production **857,000 t**, Consumption **1,416,000 t**, Imports **492,682 t** (**34.8%** of consumption; **39.5%** supply-demand gap).
- **ISNR-20 / TSR-20 Block Rubber (FY 2023–24):** Production **190,920 t** vs Consumption **684,010 t** (**72.1%** structural deficit).
- **SBR (FY 2022–23):** Production **205.4 KT** vs Consumption **335.1 KT**; Imports **166,616 MT** (**49.7%** of apparent consumption).
- **PBR (FY 2022–23):** Production **126.1 KT** vs Consumption **258.4 KT**; Imports **134,822 MT** (**52.2%** of apparent consumption).
- **Butyl Rubber (FY 2022–23):** Apparent Consumption **47.9 KT**; Imports **64,839 MT** (with **33,883 MT** exports).
- **Carbon Black (FY 2022–23):** DCPC Production **447.0 KT**; Imports **126,675 MT**; Exports **212,294 MT** (net exporter by volume, importing specialty grades).
- **1,3-Butadiene (FY 2022–23):** Production **429.4 KT** vs Consumption **316.9 KT**; Imports **8,803 MT** (~97%+ self-sufficient).
- **Styrene Monomer:** High import dependence (no major domestic monomer plant).

---

## 21. Verified Emission-Factor Register

All 15 verified and proxy emission factors (with exact units, boundaries, data nature, and verification status) are catalogued in `16_Emission_Factors` of [rubber_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Rubber/rubber_LCA_master.xlsx). Key `VERIFIED_OPENED` Indian factors:
- `EF-RBR-001`: CEA v22.0 Indian Grid (Incl. RES/Captive, FY25) = **0.7121 tCO2/MWh** (`SRC-CEA-V22`).
- `EF-RBR-002`: PCBL Carbon Black Scope 1+2 (FY26) = **2.05 tCO2e/MT** (`SRC-PCBL-IR26`).
- `EF-RBR-003`: Birla Carbon Cradle-to-Gate Global Avg (FY24) = **2.77 kg CO2e/kg** (`SRC-BIRLA-LCA24`, `PROXY_NON_INDIAN` global avg).
- `EF-RBR-004`: JK Tyre Manufacturing Scope 1+2 (FY25) = **0.5486 tCO2e/t** (`SRC-JK-BRSR25`).
- `EF-RBR-005`: NOCIL Rubber Chemicals Scope 1+2 (FY25) = **2.13 MTCO2e/MT** (`SRC-NOCIL-BRSR25`).
- `EF-RBR-013` / `EF-RBR-014`: DEFRA 2024 Container Ship (**0.01612 kg CO2e/t.km**) and HGV Artic (**0.09346 kg CO2e/t.km**) (`SRC-DEFRA-2024`).

---

## 22. Excel-Ready Structured Data Tables

All 23 Stage M tables + `README_Goal_Scope` (24 sheets total) are populated in [rubber_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Rubber/rubber_LCA_master.xlsx) with stable IDs, one value per record, separated Data Nature and Verification Status columns, and full Source ID traceability.

---

## 23. Sources and Exact References

All 23 sources (`SRC-DCPC-2023`, `SRC-SANSAD-AU164`, `SRC-RUBBER-2025`, `SRC-PIB-NR26`, `SRC-PIB-AIS142`, `SRC-JK-BRSR25`, `SRC-PCBL-IR26`, `SRC-BIRLA-LCA24`, `SRC-NOCIL-BRSR25`, `SRC-CPCB-EPR22`, `SRC-CEA-V22`, `SRC-DEFRA-2024`, plus 11 `SOURCE_FOUND_VALUE_UNCHECKED` secondary/proxy references) are documented with URLs, local filenames in `documents_downloaded/rubber/`, update methods, and next review dates in `21_Source_Register`.

---

## 24. Missing Data and Research Limitations

Twelve explicit research gaps (`GAP-RBR-001` to `GAP-RBR-012`) are logged in `23_Missing_Data_Gaps`, notably:
1. Prototype 4W EV tyre size, mass (kg), and XL/HL specification (`GAP-RBR-001`).
2. Verified EV-specific PCR compound BOM (`GAP-RBR-002`).
3. Indian NR cultivation/processing primary LCI (RRII Kerala vs NE states; `GAP-RBR-003`).
4. Plant-level Indian LCI for ESBR, SSBR, PBR, IIR, precipitated silica/HDS, TDAE oil, insoluble sulphur, ZnO, steel cord, and textile cord (`GAP-RBR-005` to `GAP-RBR-009`).
5. DGCIS FY24–FY25 country-wise trade splits and CPCB Waste Tyre EPR Portal recovery shares (`GAP-RBR-004`, `GAP-RBR-012`).

---

## 25. Assumptions and Proxy Requirements

Five formal assumptions (`ASM-RBR-001` to `ASM-RBR-005`) are logged in `22_Assumptions_Limitations`:
- WBCSD/ETRMA PCR weight ranges are used **only** as non-Indian structural context, not as an approved prototype BOM.
- PCBL Scope 1+2 (**2.05 tCO2e/MT**) must not be equated with Birla Carbon cradle-to-gate (**2.77 kg CO2e/kg**) without adding upstream CBFS emissions.
- JK Tyre (**0.5486 tCO2e/t**) represents a corporate multi-category tyre average, not PCR-only.
- Cut-off and Avoided-Burden EoL methods remain strictly separated.

---

## 26. Recommended Next Research Steps

1. **Lock Prototype Tyre Spec (`GAP-RBR-001`, `GAP-RBR-002`):** Confirm 4W EV tyre size, mass (kg), and representative EV C1 compound BOM with the engineering team.
2. **Close Indian Primary LCI Gaps:** Download and verify Apollo Tyres, CEAT, and MRF BRSR FY25 PDFs (`GAP-RBR-010`), plus Tata Chemicals (Silica) and SRF (Tyre Cord) BRSR FY25 PDFs.
3. **Integrate Ecoinvent / Indianised Proxies:** Obtain licensed Ecoinvent datasets for ESBR, SSBR, PBR, IIR, HDS silica, and Nylon 6/PET cord, regionalising electricity inputs to CEA v22.0 (**0.7121 tCO2/MWh**).
4. **Extract CPCB EPR Portal Shares (`GAP-RBR-012`):** Quantify the actual Indian EoL split across retreading, crumb rubber/CRMB, reclaimed rubber, and pyrolysis/rCB before running EoL scenarios.

---

## 27. Declared Prototype Specification, Representative BOM & Scenario LCA Results (`ASSUMPTION_APPROVED` / `SCENARIO_ONLY`)

Per team instruction to declare the most appropriate prototype tyre configuration and execute the deterministic calculation engine (`24_Declared_Prototype_BOM`, `25_LCA_Calculation_Engine`, `26_Scenario_Comparison` in [rubber_LCA_master.xlsx](file:///a:/Hackathons/IITB/ev/docs/Antigravity_Research/elements/Rubber/rubber_LCA_master.xlsx)), the following **declared baseline** is established:

- **Declared Prototype Tyre Specification (`ASSUMPTION_APPROVED`):** **Passenger 4-Wheeler EV Pneumatic Radial Tubeless Tyre (`C1`, `215/60 R17 96H XL/EV` candidate)**, **10.00 kg/tyre** (4 tyres per vehicle = **40.00 kg/vehicle**, excluding wheel rims).
- **Declared Mass-Balanced Bill of Materials (`10.00 kg/tyre`, `100.0%`):**
  - Natural Rubber (`16.0%`, `1.60 kg`), SBR (`13.0%`, `1.30 kg`), PBR/BR (`7.0%`, `0.70 kg`), Halobutyl (`5.0%`, `0.50 kg`), Carbon Black (`15.0%`, `1.50 kg`), Precipitated Silica HDS (`11.0%`, `1.10 kg`), Steel Cord & Bead Wire (`14.0%`, `1.40 kg`), Textile Cord (`4.5%`, `0.45 kg`), TDAE Process Oil (`8.5%`, `0.85 kg`), Rubber Chemicals & Additives (`6.0%`, `0.60 kg`).

### Deterministic Cradle-to-Gate (`A1–A3`) Scenario Comparison (`SCENARIO_ONLY`)

| Scenario ID | Scenario Name | Raw Materials `A1` (`kg CO2e/tyre`) | Transport `A2` (`kg CO2e/tyre`) | Tyre Mfg `A3` (`kg CO2e/tyre`) | Total Cradle-to-Gate (`kg CO2e/tyre`) | Intensity (`kg CO2e/kg`) | Per Vehicle 4 Tyres (`kg CO2e`) |
|---|---|---|---|---|---|---|---|
| `SCN-A` | Domestic-Maximised Indian Pathway | 21.86 | 0.80 | 5.49 | **28.15** | 2.82 | **112.60** |
| `SCN-B` | Current Indian Hybrid Mix (Baseline) | 27.56 | 1.60 | 6.59 | **35.75** | 3.58 | **143.00** |
| `SCN-C` | Import-Heavy / High-LUC Sensitivity | 37.34 | 2.80 | 7.50 | **47.64** | 4.76 | **190.58** |
| `SCN-D` | Low-Carbon / EAF Steel + RE Indian Pathway | 17.56 | 0.50 | 5.49 | **23.54** | 2.35 | **94.18** |

> **Governance Reminder:** All four scenarios are `SCENARIO_ONLY` calculations combining `INDIAN_PRIMARY` manufacturing/chemical/carbon-black data (`SRC-JK-BRSR25`, `SRC-PCBL-IR26`, `SRC-NOCIL-BRSR25`) with `PROXY_NON_INDIAN` elastomer/silica/textile-cord factors until Indian plant-level LCIs are obtained.
