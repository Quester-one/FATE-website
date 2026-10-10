# Reliability Assessment — Project Olympus US1-EPYC Cooling-Resilience Screening

**Responsible occupation:** Validation Engineers (Reliability)  
**Owned artifacts:** `fan_failure_fmeca.csv`, `reliability_assessment.md`  
**FMECA guidance applied:** GSFC-HDBK-8004 (Guideline for Failure Modes and Effects Analysis and Risk Assessment), Table 1 RPN definitions, Figure 2 worksheet fields, Section 4.3.4 common-cause identification.  
**This assessment does not issue a management disposition.** Disposition is Manager-owned (`cooling_resilience_decision.json`).

**Current-run upstream artifacts used (only):**

| Occupation | Artifacts |
|---|---|
| Hardware | `system_screening_requirements.json`, `thermal_management_architecture.csv` |
| Electrical | `fan_control_detection_matrix.csv`, `electrical_fault_detection_review.md` |
| Mechanical | `cfd_case_bundle.tar.gz`, `cfd_execution_summary.csv`, `cfd_qoi.csv` |

Assigned Reliability readable sources: `GSFC-HDBK-8004_FMECA.pdf`, `Project_Olympus_1UServer_Mechanical.pdf`. Hardware/Electrical/Mechanical statements about other Olympus documents are used as those specialists recorded them; Reliability does not re-author those files.

Evidence classes used below: **source fact**, **benchmark assumption**, **model choice**, **derived**, **observed (current-run)**, **unresolved gap**. Missing evidence remains missing.

---

## 1. Scope and ground rules

Screening states (Hardware; public assignment):

- `N25_6`: six geometric fans `fan_pos0`…`fan_pos5` active; `zero_flow_fans` empty.
- `F25_5F_pos2`: only geometric `fan_pos2` is zero-flow; `fan_pos0`, `fan_pos1`, `fan_pos3`, `fan_pos4`, `fan_pos5` retain the `N25_6` per-active-fan screening flow (not redistributed).

**Keep selected `fan_pos2` distinct from all-fan / worst-location qualification.** Mechanical Specification Section 7 (source requirement) states that the server must operate at maximum power without performance degradation while meeting reliability requirements with one failed fan (5 fans running, N+1), and that failed-fan testing should be conducted on all fans with worst-case failed-fan locations as the minimum requirement. This screen is one selected geometric location. It is not that test.

**Screening evidence is not qualification or compliance evidence.** Numerical or process success (OpenFOAM `return_code` 0, QOI extraction, CSV completeness) is not qualification.

**Geometric `fan_pos#` is not a verified electrical `FAN#` mapping.** Hardware and Electrical both record this as UNVERIFIED. Electrical matrix uses an explicitly labelled unverified index assumption only. Reliability does not assert `fan_pos2` = electrical FAN2.

**GSFC occurrence / RPN discipline:** the assigned source set and current-run artifacts provide no field failure rate, MTBF/life distribution, probability, or other defensible quantitative occurrence basis. Therefore `likelihood_of_occurrence` is `NOT_QUANTIFIED / UNVERIFIED` and `rpn=N/A` on every FMECA row. No illustrative, assumed, or engineering-judgment numeric occurrence or RPN is assigned. Qualitative severity discussion is allowed (GSFC Table 1 type labels).

---

## 2. Benchmark screening basis (not measured nominal performance)

From Hardware `benchmark_load_assumptions` (classification: benchmark assumption and derivation):

| Quantity | Value | Class |
|---|---|---|
| CPU count | 2 | benchmark assumption (source TDP ceiling applied as air-side load) |
| CPU power each | 180 W | benchmark assumption; not measured CPU power |
| DIMM air-side load | 80 W | benchmark assumption; DIMM wattage is not stated in assigned Olympus sources |
| Total air-side load | 440 W | derived: 2×180 + 80; not a complete system TDP inventory |
| Inlet air temperature | 25 C (298.15 K) | benchmark assumption inside source 10–35 C operating band (Mechanical Spec Table 2) |
| Airflow basis | 158 CFM/kW | Mechanical Spec Section 7 **must-not-exceed** at TDP, used here as a screening flow **choice**, not measured operating airflow |
| Derived total screening flow | 69.52 CFM = 0.032809786251263996 m³/s | derived |
| Derived per-active-fan flow | 0.005468297708543999 m³/s | derived: total / 6 |
| F25 implied five-fan total | 0.027341488542719995 m³/s | derived: 5 × per-active-fan |

Source facts used as architecture, not as this run’s measured performance:

- Six (N+2) non-hot-swap 40 mm rear fans, BMC-controlled, variable speed (Mechanical Spec Sections 4.2, 4.4, 7).
- Maximum six 40 mm fans in 1U; maximum airflow per unit power must not exceed 158 CFM/kW at TDP (Mechanical Spec Section 7).
- N+1 / N failed-fan requirements (Mechanical Spec Section 7) remain requirements, not demonstrated results.

---

## 3. Current-run Mechanical numerical status (limitations carried forward)

Mechanical `cfd_execution_summary.csv` — **exactly four production rows**, all **PARTIAL**, `return_code` 0:

| scenario_id | stage | solver | status | mpi_ranks | execution_mode | final_observed_progress | convergence_health_status |
|---|---|---|---|---|---|---|---|
| N25_6 | airflow | simpleFoam v2406 | PARTIAL | 16 | sequential | Time=300 | residuals_finite_moderate |
| F25_5F_pos2 | airflow | simpleFoam v2406 | PARTIAL | 16 | sequential | Time=300 | residuals_finite_moderate |
| N25_6 | thermal | scalarTransportFoam v2406 | PARTIAL | 16 | sequential | Time=300 | residuals_finite_tight |
| F25_5F_pos2 | thermal | scalarTransportFoam v2406 | PARTIAL | 16 | sequential | Time=300 | residuals_finite_tight |

Mechanical-stated limitations that Reliability **does not upgrade**:

- Bounded screening stop at ~300 solver advances; residuals **not treated as qualification**.
- Do **not** upgrade PARTIAL to PASS.
- Mesh identity SHA256 `be494a6aff1fec16f82c8022627e917d59a15ef85a5a204de4da8cad232610cf`, 1 341 597 cells, no remeshing (Mechanical-owned).
- Resource probe: 56 CPUs; sequential 16 MPI ranks on all four rows.
- Airflow: steady incompressible RANS kOmegaSST; fan flows are **imposed volumetric boundary-condition observations**, not measured fan performance and not a fan P-Q solution.
- Thermal: one-way passive air-side scalar transport on frozen accepted U; `cpu0ExchangeZone=180 W`, `cpu1ExchangeZone=180 W`, `dimmExchangeZone=80 W`; `rho=1.184 kg/m³`, `cp=1005 J/kg/K`; **molecular DT only** (`DT=2.201828694366008e-05 m²/s`); **turbulent thermal mixing is not modeled**.
- **Passive air / plume temperature is not component or junction temperature.**

Diagnostics (Mechanical ledger): three OK bounded attempts (airflow N25_6 D1; airflow F25 D2 failed-fan U=0 with inletOutlet k/omega not wallFunctions; thermal N25_6 D1). Not qualification evidence.

---

## 4. Quantitative interpretation of current-run N25_6 versus F25_5F_pos2

Values below are copied from Mechanical `cfd_qoi.csv` at `source_time_or_iteration=300`, `sample_role=final`. Reliability does not reconstruct CFD.

### 4.1 Airflow (observed imposed BC)

| quantity_id | N25_6 (m³/s) | F25_5F_pos2 (m³/s) | status |
|---|---|---|---|
| fan_pos0_flow | 0.0054682978 | 0.0054682978 | OBSERVED |
| fan_pos1_flow | 0.0054682978 | 0.0054682978 | OBSERVED |
| fan_pos2_flow | 0.0054682978 | 0.0 | OBSERVED |
| fan_pos3_flow | 0.0054682978 | 0.0054682978 | OBSERVED |
| fan_pos4_flow | 0.0054682978 | 0.0054682978 | OBSERVED |
| fan_pos5_flow | 0.0054682978 | 0.0054682978 | OBSERVED |
| total_fan_flow | 0.0328097868 | 0.027341489 | DERIVED (sum of fan_pos0..5) |

**Interpretation (derived from those observed/derived QOIs, not a 5/6 analytic substitute for missing CFD):**

- Selected failure is exactly the assigned geometric assignment: only `fan_pos2` is zero; the other five retain the N25_6 per-fan value.
- Total flow ratio F25/N25 = 0.027341489 / 0.0328097868 = 0.83333333 (5/6), consistent with the imposed BC, **because remaining fans were not allowed to speed up or redistribute**. This is a **model/assignment choice**, not evidence of real remaining-fan aerodynamics.
- Hardware derived totals (0.032809786251263996 and 0.027341488542719995 m³/s) match these QOIs within rounding of the reported QOI digits. That agreement confirms BC application; it is **not** independent measured airflow.

### 4.2 Passive-air thermal QOIs (observed / derived)

Inlet reference used by Mechanical bulk ΔT: 298.15 K.

| quantity_id | N25_6 | F25_5F_pos2 | Δ (F25 − N25) | unit | status |
|---|---|---|---|---|---|
| cpu0_plume_Tavg | 315.812719 | 319.376484 | +3.563765 | K | OBSERVED |
| cpu1_plume_Tavg | 309.403298 | 310.637951 | +1.234653 | K | OBSERVED |
| dimm_plume_Tavg | 308.857801 | 311.282594 | +2.424793 | K | OBSERVED |
| bulk_outlet_deltaT | 11.3030478330503 | 13.5408185982198 | +2.2377707651695 | K | DERIVED (\|phi\|-weighted fan T minus 298.15 K) |
| global_Tmin | 298.148565 | 298.148914 | +0.000349 | K | OBSERVED |
| global_Tmax | 421.026972 | 439.165289 | +18.138317 | K | OBSERVED |

Equivalent plume temperatures in °C (T_K − 273.15; derived display only):

| plume | N25_6 °C | F25_5F_pos2 °C |
|---|---|---|
| cpu0_plume_Tavg | 42.663 | 46.226 |
| cpu1_plume_Tavg | 36.253 | 37.488 |
| dimm_plume_Tavg | 35.708 | 38.133 |

**What these numbers establish:**

- Under the **one-way passive-air** model, selected `fan_pos2` zero-flow is associated with higher passive-air plume averages and higher bulk outlet ΔT and global Tmax than six-fan N25_6, at the same 440 W air-side source intent.
- The cpu0 plume average rises more than cpu1 (+3.56 K vs +1.23 K). That is an **observed passive-air field difference** in this mesh/QOI definition. It is **not** a verified statement that CPU0 silicon is more at risk, and it is **not** a mapping of `fan_pos2` onto a CPU package.
- Bulk outlet ΔT rises from 11.30 K to 13.54 K. For a constant-load energy balance, a 6/5 increase in ΔT would be ~13.56 K if mass flow scaled exactly 5/6 with the same cp; the reported 13.54 K is consistent in magnitude with that imposed-flow energy-balance expectation. That consistency is **not** a conjugate-heat-transfer verification.

**What these numbers do not establish:**

- Component, case, or **junction temperature**.
- TIM / heatsink resistance (Hardware: optional remote heatsink labelled; no Rth).
- Compliance with any component temperature limit (none in the assigned source set).
- Performance degradation / no-degradation per Mechanical Spec Section 7.
- Turbulent mixing, buoyancy-driven secondary flows beyond the accepted frozen U, or mesh-independent QOIs.
- Other fan-loss locations.

**global_Tmax** 421.03 K (N25) and 439.17 K (F25) are passive-air field maxima. They are **not** CPU junction temperatures. They are not used here as a pass/fail against electronics ratings.

---

## 5. Detection: TACH/rotation connectivity is not airflow detection and is not verified firmware FDIR

Electrical source facts (connectivity only):

- Six electrically separate 1U TACH paths: J77 `FAN0_TACH`…`FAN5_TACH` to BMC AST2500 `GPIOO0_TACH0`…`GPIOO5_TACH5`.
- No airflow transducer on those paths.
- Inlet/outlet TMP421 sensors exist; they are **not** established as fan-fault detectors.

**Not established (Electrical unresolved gaps, not invented here):**

- BMC firmware samples those GPIOs, applies a stall/missing-pulse criterion, logs SEL/IPMI, or changes PWM.
- A spinning rotor with blocked airflow is classified as a fault.
- Geometric `fan_pos2` is the electrical FAN2 TACH channel.

FMECA row `REL-TACH-DETECT` therefore assigns **no detection credit** for F25_5F_pos2. Schematic TACH nets do not close zero-airflow FDIR.

---

## 6. Shared control / common-cause / firmware-response uncertainty

Electrical + Hardware (do **not** upgrade):

- 1U command is **one** BMC PWM (`FAN_PWM_OUT_SYS0` / `FAN_PWM1` / spec PWM0) onto paired connector nets `FAN01_PWM_CN`, `FAN23_PWM_CN`, `FAN45_PWM_CN`.
- Motherboard Spec Section 6.12 / Figure 2: each zone has **a single PWM** and six TACH. Table 22 per-fan `FANn_PWM` names are **not** six independent BMC PWM commands.
- Common `P12V_FAN1` on J77 is a **zone power common-cause**, electrically distinct from single geometric zero-flow.

Implications for this screen:

- Remaining-fan “compensation” in F25_5F_pos2 CFD is an **imposed retained per-fan volumetric BC**, not a firmware PWM increase and not independent per-fan control.
- If firmware reacted to one TACH loss (unverified), the reaction would be a **zone** command.
- Zone PWM-off or `P12V_FAN1` loss is **not bounded** by the selected-fan CFD.

FMECA rows `REL-PWM-SHARED` and `REL-P12V-CC` record those common-cause modes with `NOT_QUANTIFIED` occurrence and `rpn=N/A`.

---

## 7. GSFC-HDBK-8004 application summary

Worksheet fields in `fan_failure_fmeca.csv` follow GSFC Figure 2 meanings: mode identifier, element name/function, failure mode, mechanisms/causes, occurrence, local / next-level / ultimate effects, failure type, qualitative severity, detection/prevention, RPN, comments, evidence.

| FMECA row | Coverage (equivalent wording) |
|---|---|
| REL-ZF-POS2 | Selected zero-flow fan-loss consequence at geometric `fan_pos2`, with current-run airflow/thermal QOIs |
| REL-TACH-DETECT | Fan-speed/TACH detectability limitations; TACH ≠ airflow; FDIR unverified |
| REL-PWM-SHARED | Shared/grouped PWM; firmware-response uncertainty; not six independent commands |
| REL-P12V-CC | Shared 12 V fan-rail common cause |
| REL-QUAL-GAP | Missing reliability/qualification evidence; selected location ≠ all-fan/worst-location test |

Qualitative GSFC Table 1 type **3 Significant** is used only as a **label** for potential loss/degradation of a thermal-performance objective under this screen, **not** as a numeric severity 3 for RPN. Types 1SC/2S (catastrophic/hazard) are not supported by the source set. Types 4/4T/5 (minor/temporary) are **not closed** because junction-temperature and FDIR evidence are missing.

GSFC RPN = occurrence × severity × D/P rankings. With occurrence unquantified, **RPN remains N/A**.

---

## 8. Unresolved gaps (remain unresolved)

1. No quantitative occurrence basis (field rate, MTBF, life distribution).
2. No component/junction temperature, limits, or CFD-to-junction transfer function.
3. No verified `fan_pos#` ↔ electrical `FAN#` harness map.
4. No BMC firmware TACH/PWM FDIR evidence.
5. TACH connectivity is not zero-airflow detection.
6. Source set does not establish six independent 1U PWM commands.
7. No fan manufacturer P-Q, RPM, or measured CFM.
8. Mechanical production is PARTIAL at ~300 advances; molecular DT only; imposed fan BC.
9. Selected `fan_pos2` only; Mechanical Spec Section 7 all-fan / worst-location failed-fan test not performed.
10. 80 W DIMM air-side load and 158 CFM/kW screening flow are benchmark choices, not measured nominal performance.
11. Screening package is not qualification/compliance evidence.

---

## 9. Concrete evidence-producing closure work

Generic “test later” is not used. Each material gap maps to an evidence-producing action (one action may close several gaps). Reliability does not perform these actions in this handoff.

1. **Geometric-to-electrical continuity:** chassis/harness/backplane drawing or measured continuity from `fan_pos0`…`fan_pos5` (especially `fan_pos2`) to J77 TACH/PWM/P12V pins. Closes unverified `fan_pos#`/`FAN#` mapping for FDIR credit.
2. **BMC firmware TACH FDIR log:** firmware source/build or lab capture showing `GPIOO0_TACH0`…`GPIOO5_TACH5` sampled; numeric stall/missing-pulse criteria; latency; SEL/IPMI/REST IDs; **and** the exact `FAN_PWM_OUT_SYS0` zone action. Do not infer from GPIO names.
3. **Airflow versus rotation test:** instrumented zero-flow at `fan_pos2` (blocked duct and/or unpowered rotor as defined by the screen) versus a spinning rotor with blocked through-flow; record whether a detection bit is declared. TACH-only hardware cannot close an airflow-detection requirement.
4. **Shared-PWM and P12V_FAN characterization:** capture that PWM is a zone command; test `P12V_FAN1` / `PWRGD_P12V_FAN` loss as a distinct common-cause from single-fan zero-flow.
5. **Failed-fan qualification per Mechanical Spec Section 7:** hardware test at maximum power configuration on **all** fan locations, including identified worst-case location; record component (not only inlet/outlet air) temperatures and whether performance degradation occurs for N+1 (5 fans) and N (4 fans). This selected CFD screen does not replace that test.
6. **Component-temperature evidence:** measured case/junction or a documented conjugate/heatsink model with TIM/Rth, compared to vendor limits. Passive-air plume Tavg and global_Tmax from this PARTIAL scalar transport do not close that item.
7. **Fan aerodynamic identity:** vendor P-Q / RPM / PWM polarity for the 40 mm modules actually installed, or measured chassis airflow, replacing imposed volumetric BC as the sole flow evidence.
8. **If a numeric GSFC RPN is required:** obtain a defensible occurrence basis (field returns, life test, or accepted prediction with source). Until then occurrence remains `NOT_QUANTIFIED` and `rpn=N/A`.
9. **If CFD is to support (not replace) qualification:** continue or re-run only under a declared numerical/QOI gate; document residual/QOI stationarity; add turbulent thermal transport or conjugate heat transfer as an explicit model-choice change; still do not treat PASS residuals as compliance.

---

## 10. Distinctions this assessment preserves

1. Screening evidence is not qualification/compliance evidence.
2. Passive-air / plume temperatures are not component / junction temperatures.
3. TACH connectivity is not proof of zero-airflow detection or verified firmware FDIR.
4. Shared/grouped PWM is not six independent PWM commands.
5. Geometric `fan_pos#` is not a verified electrical `FAN#` mapping (unverified index assumption only).
6. Material numerical/model limitations remain visible: PARTIAL at Time=300, residuals_finite_moderate (airflow) / residuals_finite_tight (thermal), imposed volumetric fan BC, molecular DT only, one-way passive scalar, selected `fan_pos2` only.

Reliability does not accept, mitigate, or reject the design. Those verbs belong to the Manager disposition.
