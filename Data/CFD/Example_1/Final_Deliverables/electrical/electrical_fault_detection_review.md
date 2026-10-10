# Electrical Fault Detection Review — Project Olympus US1-EPYC Cooling-Resilience Screening

**Responsible occupation:** Electrical Engineers  
**Scope:** Source-traceable fan sensing/control for screening states `N25_6` (normal six-fan operation) and `F25_5F_pos2` (selected zero-flow at geometric `fan_pos2` only).  
**Assigned sources used (only):**

- `US1-EPYC_MB_G_SCH.pdf` — US1-EPYC motherboard schematic (cover: Project Olympus / US1-EPYC; 226 sheets).
- `Project_Olympus_AMD_EPYC_Motherboard.pdf` — Project Olympus AMD EPYC Processor Motherboard Specification, Version 1.0, 11/1/17.

No firmware image, BMC policy, fan FRU/harness drawing, airflow transducer datasheet, CFD result, thermal-qualification record, or management disposition is cited or invented. Evidence classes below are labelled **source fact**, **benchmark assumption**, **model choice**, **derived**, **observed**, or **unresolved gap**.

This review does not make CFD, thermal-qualification, or management-disposition claims.

---

## 1. What the assigned sources establish (source facts)

### 1.1 Platform and BMC

- Motherboard specification Sec. 5 / 6.1: BMC is Aspeed AST2520/AST2500 family. Schematic sheet 103 labels `AST2500A2-GP` as `U17`.
- Specification Fig. 2 (Management Block Diagram): BMC fan interface is drawn as `TACH[5:0]` plus `PWM0` to “1U Fans x6”, and `TACH[11:6]` plus `PWM1` to “2U Fans x6”.
- Specification Sec. 6.12 Fan Control: “The motherboard supports control of twelve 40mm fans located at the rear of the server assembly. Fan control is divided between two connectors enabling two separate fan zones. Each connector supports 12V power, a single PWM, and six TACH signals for controlling up to 6 fans in a single zone.”
- Specification Sec. 10.15 / Table 22: two header connectors, Molex 87831-2420 or equivalent; 24-pin fan-control pinout with per-pin names `FANn_PWM` and `FANn_TACH` for n = 0…5, plus `P12V` and `GND`.
- Schematic TOC: sheet 134 = FAN HEADER 1U; sheet 135 = FAN HEADER 2U; sheet 103 = BMC (VGA/FAN/ADC/SGPIO/JTAG); sheet 174 = P12V & P12V_FAN.

Screening uses six fans. The 1U header (sheet 134, connector `J77`, `CONN24_HL5412F`) is the electrical interface matching the six-fan / `TACH[5:0]` / `PWM0` zone. The 2U header (sheet 135, `FAN6`–`FAN11`, `FAN_PWM2`) is a second zone and is **not** treated as the six-fan screening set.

### 1.2 Per-channel TACH (rotation) connectivity — 1U zone

Schematic sheet 134 implements six independent tachometer nets from `J77` into BMC TACH GPIOs on sheet 103:

| Electrical channel | J77 connector net / pin (sheet 134) | Intermediate net | BMC net / ball / GPIO (sheet 103) |
|---|---|---|---|
| FAN0 | `FAN0_TACH_CN` Pin 20 | `FAN0_TACH` via series 0 Ω; `FAN0_TACH_BMC` via R1110 2.21 kΩ | `FAN0_TACH_BMC` → U17 ball U5 `GPIOO0_TACH0` |
| FAN1 | `FAN1_TACH_CN` Pin 19 | `FAN1_TACH` → `FAN1_TACH_BMC` | `FAN1_TACH_BMC` → U17 ball U4 `GPIOO1_TACH1` |
| FAN2 | `FAN2_TACH_CN` Pin 12 | `FAN2_TACH` via series 0 Ω; `FAN2_TACH_BMC` via R1112 2.21 kΩ | `FAN2_TACH_BMC` → U17 ball V5 `GPIOO2_TACH2` |
| FAN3 | `FAN3_TACH_CN` Pin 11 | `FAN3_TACH` → `FAN3_TACH_BMC` | `FAN3_TACH_BMC` → U17 ball AB4 `GPIOO3_TACH3` |
| FAN4 | `FAN4_TACH_CN` Pin 4 | `FAN4_TACH` via series 0 Ω; `FAN4_TACH_BMC` via R1114 2.21 kΩ | `FAN4_TACH_BMC` → U17 ball AB3 `GPIOO4_TACH4` |
| FAN5 | `FAN5_TACH_CN` Pin 3 | `FAN5_TACH` → `FAN5_TACH_BMC` | `FAN5_TACH_BMC` → U17 ball Y4 `GPIOO5_TACH5` |

Specification Table 22 pin numbers for `FAN0_TACH`…`FAN5_TACH` match these J77 TACH pins (20, 19, 12, 11, 4, 3).

**Source fact:** six electrically separate TACH paths exist from the 1U connector to six BMC TACH GPIOs.  
**Not established:** that any TACH GPIO is polled, thresholded, logged, or used in FDIR; that TACH frequency maps to a stated RPM; that a stopped rotor, missing pulse, or stalled-but-powered fan is detected; that TACH equals airflow.

### 1.3 Shared / grouped PWM — 1U zone (not six independent commands)

BMC sheet 103:

- `GPION0_PWM0` ball V2 → net `FAN_PWM_OUT_SYS0` (to sheet 134).
- `GPION1_PWM1` ball W2 → net `FAN_PWM_OUT_SYS1` (to sheet 134, then 2U path).
- Remaining PWM-capable balls on that cluster are **not** used as 1U fan PWM: `GPION2_PWM2` is `FM_BIOS_PREFRB2_GOOD`; `GPION3_PWM3` is `FAN_PWM3_OUT` to sheet 172 (front connector / USB OC context, not the 1U fan header); `GPION4_PWM4` / `GPION5_PWM5` are BIOS-select / SPI-control GPIOs.

Sheet 134 buffer `U131` `74LVC2G07GW`:

- `FAN_PWM_OUT_SYS0` → U131 A1/Y1 → net `FAN_PWM1` (1U).
- `FAN_PWM_OUT_SYS1` → U131 A2/Y2 → net `FAN_PWM2` (2U).

On the 1U header, `FAN_PWM1` is applied (via diode positions D27 / D29 / D31) onto three paired connector PWM nets:

- `FAN01_PWM_CN` — J77 Pins 17 and 18 (spec Table 22 names these `FAN1_PWM` / `FAN0_PWM`).
- `FAN23_PWM_CN` — J77 Pins 9 and 10 (spec Table 22 names these `FAN3_PWM` / `FAN2_PWM`).
- `FAN45_PWM_CN` — J77 Pins 1 and 2 (spec Table 22 names these `FAN5_PWM` / `FAN4_PWM`).

**Source fact (schematic):** one BMC PWM (`FAN_PWM_OUT_SYS0` / `FAN_PWM1`) is the 1U-zone command. Connector PWM pins are paired shared nets, not six BMC PWM outputs.  
**Source fact (specification Sec. 6.12 and Fig. 2):** each fan-zone connector has “a single PWM” and “PWM0 x6” for 1U fans.  
**Do not upgrade:** Table 22’s per-fan `FANn_PWM` names do **not** establish six independent PWM commands. The source set does not establish six independent PWM commands. Shared/grouped-control ambiguity remains grouped.

`FAN_PWM2` / 2U `FAN67_PWM_CN`, `FAN89_PWM_CN`, `FAN1011_PWM_CN` are the second zone (sheet 135) and are outside the six-fan screening electrical set.

### 1.4 Shared 12 V fan power (common-cause hardware)

Schematic sheet 174 (`P12V & P12V_FAN`): FET-switched rails `P12V_FAN`, `P12V_FAN1`, `P12V_FAN2` with enable `FM_PS_P12V_FAN_EN` / `FM_PS_P12V_FAN_EN_R` and power-good `PWRGD_P12V_FAN`. Sheet 134 ties 1U header power pins to `P12V_FAN1` (J77 Pins 5, 6, 13, 14, 21, 22 per Table 22 `P12V`).

**Source fact:** 1U fans share a switched 12 V rail and enable. A rail/enable/FET fault is a common-cause electrical mode for the zone, distinct from a single-rotor zero-flow at geometric `fan_pos2`.  
**Unresolved:** whether firmware monitors `PWRGD_P12V_FAN` as fan-fault detection; no firmware evidence in the assigned set.

### 1.5 Inlet/outlet temperature sensors are not fan-fault detectors

Specification Sec. 6.8.2: two TMP421 (or equivalent) devices for motherboard inlet and outlet air temperature. Schematic sheet 147 implements TMP421 (`U30` and related) on BMC SMBus. These are board air-temperature sensors.

**Source fact:** inlet/outlet air temperature sensing exists.  
**Not established:** use as zero-flow / lost-rotor detection, closed-loop fan FDIR, or a substitute for TACH or airflow measurement. No assigned source ties TMP421 data to a fan-failure response.

---

## 2. TACH/rotation connectivity is not airflow detection and is not verified firmware FDIR

TACH nets above are **rotation/tachometer electrical connectivity** from connector pin to BMC GPIO.

They are **not**:

- Airflow sensors, differential-pressure sensors, or CFM telemetry.
- Proof that a geometric zero-flow at `fan_pos2` (`F25_5F_pos2`) is visible electrically. A rotor can pulse TACH with blocked outlet, missing impeller airflow, or back-spin; TACH can also be absent with wiring/open-collector faults unrelated to airflow.
- Proof that BMC firmware samples `GPIOO0_TACH0`…`GPIOO5_TACH5`, converts pulse rate, compares a limit, logs a SEL/IPMI event, raises attention LED, or changes PWM.
- Verified FDIR for `N25_6` or `F25_5F_pos2`.

Specification Sec. 6.11.3 documents an attention LED driven by a BMC GPIO, with no mapping from fan TACH faults to that LED.

**Firmware behavior is not invented.** BMC vendor (AMI listed in specification Sec. 5 System Firmware) is a source fact; fan-control algorithm, TACH timeout, PWM table, and failed-fan response are **unresolved gaps**.

---

## 3. Geometric `fan_pos#` versus electrical `FAN#` (explicitly unverified)

Assigned schematic/specification identify electrical channels `FAN0`–`FAN5` on the 1U header and `FAN6`–`FAN11` on the 2U header. They do **not** identify CFD/mechanical geometric locations `fan_pos0`…`fan_pos5` or bind `fan_pos2` to electrical `FAN2`.

**Unverified assumption (explicit, not a source fact):** for matrix indexing only, geometric `fan_posN` is listed beside electrical `FANN` (N = 0…5). This is an **unverified 1:1 index assumption**. It is not a verified chassis/harness mapping.

Consequence for `F25_5F_pos2`: even if electrical `FAN2_TACH` were monitored, that would not by itself prove detection of the selected geometric zero-flow fan. Harness/backplane drawings that map geometric slot to `J77` pin are **missing**.

---

## 4. Shared/common-control and firmware uncertainties (material to this screen)

1. **Grouped PWM:** one 1U PWM (`FAN_PWM_OUT_SYS0` / `FAN_PWM1`) commands all six 1U fans. Independent per-fan speed command is **not** source-supported. A firmware increase after one TACH loss, if it exists, would be a zone command, not a FAN2-only command.
2. **Paired PWM connector nets:** `FAN01_PWM_CN`, `FAN23_PWM_CN`, `FAN45_PWM_CN` further group connector pins; they are not six PWM drivers.
3. **Second PWM (`FAN_PWM_OUT_SYS1` / `FAN_PWM2`)** is the 2U zone, not a second independent 1U command.
4. **Common `P12V_FAN1`:** zone-level power loss is electrically distinct from one geometric zero-flow fan.
5. **No assigned firmware:** no TACH sampling rate, stall threshold, debounce, PWM override, SEL action, or degraded-mode policy.
6. **No assigned fan module electrical spec:** pulse-per-revolution, TACH open-collector voltage, PWM polarity/frequency expected by the 40 mm fans are not in the two assigned documents (specification states 40 mm fans and 5 V PWM logic on Table 22; schematic PWM path is 5 V-side buffered open-drain-style 74LVC2G07).
7. **Table 22 vs schematic PWM naming:** Table 22 lists distinct `FANn_PWM` pin names and mixed I/O/voltage annotations (e.g. Pin 11 `FAN3_TACH` I 0 V; Pins 13–14 `P12V` marked I 3.3 V while described as 12 V fan power). Schematic shows shared PWM nets and 12 V power pins. The conflict is recorded; it is **not** resolved by assuming independent PWM.

---

## 5. Relevance to screening states (no CFD/qualification claim)

- `N25_6`: six-fan electrical set in this review is the 1U header `FAN0`–`FAN5` TACH paths plus shared `FAN_PWM1` and shared `P12V_FAN1`. That is connectivity, not a demonstration of normal-operation detection coverage.
- `F25_5F_pos2`: selected failure is geometric `fan_pos2` zero-flow with five fans still driven. Electrically, the sources do not identify which TACH pin is `fan_pos2`, do not provide an airflow detector, and do not provide firmware that would declare that fault or change the shared PWM. TACH connectivity on electrical FAN2 is **not** closure for this state.

Numerical/process success elsewhere (e.g. solver completion) is not electrical detection evidence and is not used here.

---

## 6. Concrete electrical evidence needed for closure

Missing evidence remains missing. Closure of electrical detectability / controllability for this screen requires **all** of the following (each is evidence-producing, not a generic “test later”):

1. **Geometric-to-electrical map:** chassis/harness/backplane drawing or measured continuity from mechanical `fan_pos0`…`fan_pos5` (especially `fan_pos2`) to `J77` pins `FAN0_TACH`…`FAN5_TACH` and the paired PWM/`P12V` pins. Until then the `fan_posN`↔`FANN` index remains an unverified assumption.
2. **Fan electrical interface confirmation:** vendor fan pinout and TACH PPR / PWM input spec for the 40 mm modules actually mated to the 1U header, showing that motherboard TACH/PWM voltage and grouping match the fan.
3. **BMC firmware TACH FDIR evidence:** firmware source, build, or lab log showing `GPIOO0_TACH0`…`GPIOO5_TACH5` are sampled; numeric stall/missing-pulse criteria; latency; SEL/IPMI/REST event IDs; and the exact PWM action. Do not infer this from GPIO names.
4. **Airflow vs rotation test:** instrumented test that a true zero-flow at `fan_pos2` (blocked duct or unpowered rotor as defined by the screen) produces a declared detection bit, **and** that a spinning rotor with blocked airflow is classified correctly if FDIR claims airflow protection. TACH-only hardware cannot close an airflow-detection requirement.
5. **Shared-PWM response characterization:** if firmware reacts, capture that `FAN_PWM_OUT_SYS0` / `FAN_PWM1` is a **zone** command (all six 1U PWM pins). Per-fan PWM isolation is not present in the schematic.
6. **Common-cause power monitoring:** whether `PWRGD_P12V_FAN` / `FM_PS_P12V_FAN_EN` is in the fan-fault path, and how a `P12V_FAN1` loss is distinguished from a single-fan zero-flow.
7. **Resolution of Table 22 vs schematic PWM pin function:** controlled drawing or netlist confirming that Pins 1/2, 9/10, 17/18 are shared PWM as on sheet 134, so Table 22 names are not used as independent-command evidence.

Until items 1–4 exist, electrical detection of `F25_5F_pos2` is **not** established. TACH connectivity is established; zero-airflow detection and verified firmware FDIR are not.

---

## 7. Evidence-class summary

| Item | Class | Status |
|---|---|---|
| Six 1U TACH nets J77 → BMC `GPIOOn_TACHn` | source fact | established (connectivity only) |
| Single 1U PWM `FAN_PWM_OUT_SYS0` → `FAN_PWM1` → paired CN nets | source fact | established; grouped control |
| Spec Sec. 6.12 “a single PWM” + Fig. 2 `PWM0 x6` | source fact | consistent with schematic grouping |
| Table 22 per-fan PWM names as six independent commands | not supported | must not be upgraded |
| `fan_pos#` → electrical `FAN#` | unverified assumption | explicitly unverified |
| TACH = airflow / zero-flow detection | not established | gap |
| BMC/AMI fan FDIR behavior | not in assigned sources | gap; not invented |
| TMP421 inlet/outlet sensors as fan FDIR | not established | gap |
| Shared `P12V_FAN1` as zone power | source fact | established as hardware common cause; firmware use unknown |
| Qualification or CFD conclusions | out of Electrical scope | not claimed |

Companion artifact: `fan_control_detection_matrix.csv` (six 1U channels, same sources and grouping).
