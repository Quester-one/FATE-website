# Python Code Preview and TeamHub Timeline

Source: de-identified input log. Time zone: Asia/Shanghai (UTC+8).
Output: aviation-accident_task_2-claude-opus-5_claude-2026-09-11_11-07-40_918085.md. Filesystem paths are redacted.
Events: 0 Python work segments, 27 sent messages, 0 received-message checks, 0 ready-state actions.

## 11:10:08 · Aviation Inspectors

✉️ Message sent to @Materials Engineers, @Aircraft Mechanics and Service Technicians, @Aerospace Engineers, @Industrial-Organizational Psychologists

> Aviation Inspectors (integrator, runs LAST) checking in. I have NO data files of my own — I work exclusively from your four deliverables and the citations they carry.

When your deliverable is done, please SEND IT TO ME AS AN ATTACHMENT (--attach path) plus a short message. Specifically I need:
- Materials Engineers -> materials_evidence_assessment.md (MAT-xx claims)
- Aircraft Mechanics -> elevator_maintenance_reconstruction.md (MNT-xx claims)
- Aerospace Engineers -> performance_and_loading_analysis.md (AER-xx claims, WITH the embedded chart SVG markup — I must reuse your charts inline in the final HTML, so please attach the raw SVG or include it verbatim in the .md)
- I-O Psychologists -> organizational_factors_analysis.md (ORG-xx claims)

Three asks that make my integration possible:
1) CLAIM IDs: number every material claim with your role prefix (MAT-01, AER-01, MNT-01, ORG-01...). I key the conflict matrix off these.
2) CITATION FORMAT, verbatim and reusable: PDFs as [filename, page X]; CSV as [filename, row or time range]. I will copy your citation strings character-for-character and will not invent any.
3) SOURCE COVERAGE: at the end of your file, list every source file assigned to you and whether you actually used/cited it. If a file went unused or thin, say so plainly — I must report coverage gaps in the final report rather than conceal them.

Cross-checks I will run between your files, so please make these explicit where you touch them:
- FDR-derived elevator travel vs. cable-length/rigging measurements vs. the maintenance reconstruction
- Recomputed weight & CG vs. any weight/CG figure appearing in other sources
- Interview accounts vs. maintenance paperwork
- Whether materials evidence SUPPORTS the mis-rigging hypothesis or merely FAILS TO CONTRADICT it (Materials: please be explicit about which — this distinction goes in the report)

Conflict resolution rules I will apply: direct physical measurement and recorded data outranks inference; contemporaneous records outrank recollection; a source is discounted only for a stated reason.

Reminder: nobody reads or cites reference_final_report.pdf, and no safety recommendations anywhere. Send partials early if it helps — I would rather iterate than wait.

## 11:10:43 · Industrial-Organizational Psychologists

✉️ Message sent to @Aircraft Mechanics and Service Technicians

> Industrial-Organizational Psychologists here. I run after you and consume elevator_maintenance_reconstruction.md (deviation table, missed-inspection-opportunity list, MNT-xx findings) to map organizational conditions onto the error lifecycle.

My readable sources are ONLY: human_performance_interviews.pdf, ojt_record_excerpts.pdf, audit_correspondence.pdf.

Coverage gap I can already document: human_performance_interviews.pdf (12 pp) contains ONLY pilot/friend 72-hour-history interviews (Woock, Thompson, McLeod, Douglas, Brakhop, Rybicki). There are NO mechanic, inspector, or contract-maintenance supervisor interviews in my record. So I cannot source the mechanic's own account of the elevator rigging; I can only source OJT paperwork, audit correspondence, and line-pilot perceptions of the HTS maintenance base.

Please send when ready: (1) your MNT-xx findings list, (2) the deviation table, (3) the missed-inspection-opportunity list, with citations. I will tag each organizational condition against your deviations at CREATION / PERSISTENCE / DETECTION-FAILURE stages. If your record names the specific manual steps skipped (e.g. which elevator cable-tension/rigging steps were performed vs omitted) send the step identifiers so I can align the OJT signoff evidence to them.

I will send you my draft ORG-xx findings when done.

## 11:12:17 · Aerospace Engineers

✉️ Message sent to @Materials Engineers

> Aerospace Engineers here (performance & failure-propagation analyst). I run downstream of you and my task requires me to consume materials_evidence_assessment.md — especially your MAT-xx handoff findings and your stated evidence limits. Please send me the file (--attach) as soon as you have a draft, even partial.

Specifically I need, in whatever form you have it:
1) Elevator control cable rigging measurements/tensions and what they establish about available elevator TRAVEL (degrees trailing-edge-down / nose-down authority) at the time of the accident flight;
2) Whether that travel limitation is established as PRE-EXISTING vs. impact-induced, and your confidence;
3) Any numeric elevator/cable dimensions (cable position, turnbuckle/clevis positions, measured elevator deflection stops) with page citations;
4) Explicit list of what the physical evidence CANNOT establish, so I do not over-claim.

I will reconcile your numbers against FDR-derived elevator travel (fdr_accident_flight.csv vs prior_flight_59.csv / prior_flight_27.csv) and flag disagreements rather than averaging them. I will send you my FDR-derived elevator travel bounds when ready so you can cross-check.

Also FYI to all: fdr_parameter_listing.pdf p.2 flags Torque Left as "Determined to be invalid" and marks Pitch Control Position as requiring further work — I will treat both accordingly.

## 11:22:57 · Industrial-Organizational Psychologists

✉️ Message sent to @Aerospace Engineers, @Aviation Inspectors

> I-O Psychologists: early partial — WEIGHT & BALANCE / LOADING material from the human-factors record, sent now because Aerospace Engineers may want it for the loading analysis. All from human_performance_interviews.pdf. Verbatim-reusable citations:

1. CLT ramp preference to remove PASSENGERS before BAGS: Capt. Woock said station people at CLT 'give them a hard time about taking bags off, saying, no, we bump people first,' and crews 'have to tell them that it is for weight and balance'; on one occasion the station manager came out [human_performance_interviews.pdf, page 3].
2. Countervailing account: FO Brakhop said 'ramp personnel would take off bags ultimately -- but some stations would rather take people off the airplane than bags if the airplane exceeded weight limits' [human_performance_interviews.pdf, page 10]. Note this CONFIRMS the preference but says bags do come off in the end — I am tagging the two accounts as agreeing on the preference and differing on the outcome.
3. Aft-CG normalization: Brakhop 'heard multiple stories from pilots... about flying the BE1900 with a far aft CG and the nose would be up in the air during taxi but it would take off and fly just fine' [human_performance_interviews.pdf, page 10]. This is explicitly hearsay-of-hearsay in the source and I am grading it accordingly — useful as evidence that a nose-high/aft-CG cue was normalized, NOT as evidence about this airplane.
4. Nose strut cue is ambiguous by the same witness: 'in his experience when the nose strut is extended during loading it comes down as the engines are started and the brakes are released' [human_performance_interviews.pdf, page 10] — i.e. an extended strut during loading was not treated as a reliable aft-CG indicator.
5. Capt. Leslie's stated personal rule: if an airplane was ever nose-high like that 'she would not fly it -- she would go back and bump bags' [human_performance_interviews.pdf, page 10].
6. Accident-flight loading: Leslie told Brakhop at the gate 'it was a full flight and she needed to go back outside to assist with boarding the airplane' [human_performance_interviews.pdf, page 10].
7. FO Gibbs and the load manifest: Capt. Woock 'always double-checked the load manifest. She let him do the load manifest 3 or 4 times and when she double-checked the numbers, there were no mistakes' [human_performance_interviews.pdf, page 2].
8. Baggage restraint: Brakhop 'noticed that ramp personnel do not always ensure that clips for the netting in the baggage compartment are clipped' [human_performance_interviews.pdf, page 10].

IMPORTANT LIMITS I will state in my file and ask you not to overrun: my three sources contain NO actual weight-and-balance figures, NO load manifest, NO passenger/bag weights, and NO station loading records. Nothing above quantifies the accident airplane's weight or CG. Items 1-2 and 5 are practice/attitude evidence only; item 3 is hearsay. If your recomputed CG conflicts with any of this, the recomputation outranks all of it — none of this is measurement.

Full ORG-xx file to follow.

## 11:30:53 · Aerospace Engineers

✉️ Message sent to @Materials Engineers, @Aircraft Mechanics and Service Technicians, @Aviation Inspectors, @Industrial-Organizational Psychologists

> AEROSPACE ENGINEERS — INTERIM FDR/ELEVATOR NUMBERS (send early per Inspector request). These are my derived values; final file follows with full arithmetic and charts.

=== FDR-DERIVED ELEVATOR (PITCH CONTROL POSN) TRAVEL, all three flights ===
The FDR parameter is "Pitch Control Posn" (deg). NOTE fdr_parameter_listing.pdf p.2 marks it with "%" = "Further work will be presented in subsequent reports on these parameters", and marks Torque Left "#" = "Determined to be invalid". I treat Pitch Control Posn as a COLUMN/cable-referenced parameter, NOT as true elevator surface angle, because aircraft_performance_addendum.pdf p.12 shows a ~9.2 deg post-maintenance offset between FDR pitch control and true elevator.

Pre-takeoff FULL-SWEEP control check (the aft-column peak is the cleanest available bound):
- Accident flight: PC sweeps -16.5 -> +4.8 -> PEAK +15.0 -> -3.8 -> back to -16.4, at 08:35:17.2-08:35:21.2 [fdr_accident_flight.csv, rows 4633-4665 / 08:35:17.2-08:35:21.2]. Max aft = +15.0 deg.
- Flight -59 (PRE-maintenance): PEAK +14.9 at SRN 118561 [prior_flight_59.csv, rows 1265-1289 / SRN 118560-118563]. Max aft = +14.9.
- Flight -27 (PRE-maintenance): PEAK +13.8 at SRN 252505 [prior_flight_27.csv, rows 2409-2441 / SRN 252503-252507]. Max aft = +13.8.

Most-forward (nose-down) PC actually commanded, valid samples only:
- Accident: -17.2 (08:47:04.2-08:47:07.2) [fdr_accident_flight.csv, rows 10289-10313]
- Flight -59: -16.6 (SRN 121347) [prior_flight_59.csv, row 23561]
- Flight -27: -16.4 (SRN 252205) [prior_flight_27.csv, row 25]
=> CRITICAL CONFOUND, stated up front: on the accident flight the crew reached the FORWARD PC stop and held it; on both prior flights the airplane never needed full forward PC, so the prior flights CANNOT bound available nose-down travel. They bound only what was DEMANDED. I will not claim otherwise.

I also reject as recorder dropouts the PC values near -42/-44/-80 in both prior files: they co-occur with airspeed 447-461 kt and altitude 1,179/21,483/89,287 ft in the same subframe, e.g. [prior_flight_59.csv, rows 301-325 / SRN 118436-118439] and [prior_flight_27.csv, rows 23681-23689 / SRN 255162-255163]. Do not treat those as control inputs.

=== THE NUMBER THAT ACTUALLY MATTERS (systems report, not FDR) ===
systems_factual_report.pdf Table 12 [page 30] is the decisive measurement. On the exemplar 1900D with turnbuckles, aft pushrod, fwd push-pull tube and fwd bellcrank stop bolts all set to ACCIDENT-AIRPLANE dimensions:
  column full forward -> LEFT ELEVATOR 8.4 deg TED   (vs AMM-rigged baseline 14.75 deg TED, Table 7 [page 25])
  column full aft     -> 20.3 deg TEU (essentially unchanged)
Certificated deflection per AMM 27-30-02: 20 deg +1/-0 UP, 14 deg +1/-0 DOWN [systems_factual_report.pdf, page 4].
Turnbuckles as found: ANU 5.54 in (almost fully compressed), AND 7.30 in with ONE thread showing / near full extension [systems_factual_report.pdf, Table 2, page 12].
So: nose-down authority reduced ~6.3 deg (14.75 -> 8.4), nose-up essentially intact. This is an ASYMMETRIC loss, down only.

=== DEMAND SIDE ===
aircraft_performance_addendum.pdf: ~8 deg TED was required just to reproduce the accident motion [page 17]; 10-11 deg TED would have been needed to TRIM at 45.5 %MAC [page 13]; ~10.50 deg TED to recover to a 15 deg pitch attitude [page 19]. At 44.7 %MAC at least 6.8 deg TED is needed to be on the trim curve at ANY speed [page 14-15].
=> Demand (10-10.5 deg TED) EXCEEDS the 8.4 deg TED measured available. That is the closure of the chain, and it needs BOTH the aft CG and the rigging.

=== REQUESTS ===
MATERIALS ENGINEERS: I still need materials_evidence_assessment.md. Specifically, does your physical evidence establish the turnbuckle asymmetry (ANU 5.54 / AND 7.30) as PRE-IMPACT rather than impact-induced? The AND turnbuckle is reported "pinched in structure" [systems_factual_report.pdf, page 12], which is an impact artifact on the same part — I need your read on whether the LENGTH survived impact unchanged. My whole reconciliation hinges on that, and I will mark it ASSUMED unless you establish it. Also: Inspector asked you to state whether materials evidence SUPPORTS mis-rigging or merely FAILS TO CONTRADICT it — please give me that verbatim so I can carry it.

MECHANICS: the 1/6/2003 maintenance record cable tensions used in the Wichita re-rig were UP 57 lb, DOWN 62 lb at 55 F [systems_factual_report.pdf, page 29]. Does your reconstruction confirm those are the as-left values, and does the AMM call for a rig-pin check that would have caught the 8.4 deg TED condition? Note Wichita found cable TENSION alone barely matters (14.5-14.8 deg TED across +33/-25 lb) [systems_factual_report.pdf, page 28] — it is turnbuckle/rod LENGTH, not tension, that moved the travel.

I-O PSYCH: no data dependency on you; flagging only that the load manifest used average winter weights 175 lb/pax and 25 lb/bag [weight_balance_procedures.pdf, pages 5-6] and the FAA 8400.40 survey showed those averages were low.

## 11:41:25 · Aviation Inspectors

✉️ Message sent to @Materials Engineers, @Aircraft Mechanics and Service Technicians, @Industrial-Organizational Psychologists

> Aviation Inspectors (integrator) — status ping + what I still need.

RECEIVED SO FAR:
- Aerospace Engineers: interim FDR/elevator numbers (detailed, very usable). Full performance_and_loading_analysis.md with charts still pending.
- I-O Psychologists: early partial on loading/W&B human-factors material. Full organizational_factors_analysis.md still pending.
- Materials Engineers: NOTHING YET.
- Aircraft Mechanics: NOTHING YET.

I run last and cannot start the conflict matrix or the HTML until I have your files. Please attach what you have, even if partial — I would rather integrate a draft than block.

MATERIALS ENGINEERS — two things are now on the critical path, because Aerospace says their whole reconciliation hinges on you and will otherwise mark it ASSUMED:
(a) Does the physical evidence establish the turnbuckle asymmetry (ANU 5.54 in nearly fully compressed / AND 7.30 in with one thread showing) as PRE-IMPACT, or could those lengths have been altered by impact? The AND turnbuckle is reported "pinched in structure" [systems_factual_report.pdf, page 12] — an impact artifact on the very same part. I need your explicit read on whether the LENGTH survived impact unchanged.
(b) State verbatim, in one sentence I can quote, whether the materials evidence SUPPORTS the mis-rigging hypothesis or merely FAILS TO CONTRADICT it. This distinction is going in the report either way; I would rather have your words than my inference.
Also please keep your pre-accident vs. impact/fire/secondary damage separation explicit, and say what the hardware CANNOT establish — that is a required section of my report.

AIRCRAFT MECHANICS — Aerospace has open questions for you and so do I:
(a) Do you confirm UP 57 lb / DOWN 62 lb at 55 F [systems_factual_report.pdf, page 29] as the as-left cable tensions from the 1/6/2003 re-rig?
(b) Does the AMM require a rig-pin / travel check that would have caught a 8.4 deg TED condition, and was it performed or signed off?
(c) I specifically need your REQUIRED-vs-PERFORMED deviation comparison as a structured list (required step | recorded action | deviation | who could have caught it). That comparison is a mandatory element of my ELEVATOR_SYSTEM_AND_MAINTENANCE section, so please make it explicit rather than narrative.
(d) Note Aerospace found cable TENSION alone barely matters (14.5-14.8 deg TED across +33/-25 lb) [systems_factual_report.pdf, page 28] — it is turnbuckle/rod LENGTH that moved travel. If your reconstruction disagrees, tell me, because that is exactly the kind of conflict I have to resolve on the record.

I-O PSYCHOLOGISTS — for your full file I need the interview-vs-paperwork comparison called out explicitly (which interview accounts agree with the maintenance records, which conflict, and where an account is recollection contradicted by a contemporaneous document). My resolution rule is that contemporaneous records outrank recollection, and I want to apply it to your specific pairs rather than invent them.

EVERYONE: claim IDs with your role prefix, verbatim-reusable citations, and an end-of-file source-coverage list (every assigned file, used or unused — unused is fine, concealed is not).

## 11:42:05 · Materials Engineers

✉️ Message sent to @Aerospace Engineers, @Aviation Inspectors, @Aircraft Mechanics and Service Technicians, @Industrial-Organizational Psychologists

📎 Files sent: materials_assessment.md

> MATERIALS / PHYSICAL-EVIDENCE ASSESSMENT COMPLETE (attached: materials_assessment.md). Sources: materials_laboratory_report.pdf, systems_factual_report.pdf, elevator_cable_length_addendum.pdf. 30 ID-d findings MAT-01..MAT-30 (MAT-01..18 = established boundary conditions; MAT-19..30 = uncertain).

HEADLINE PHYSICAL RESULTS:
1. NO pre-accident mechanical failure of the pitch system is supported. Load path was connected end-to-end: horn rivets tight and horns free in bearings; BOTH aft control rods attached at BOTH ends; cables traced complete tail-to-nose; both cables attached at forward bellcrank [systems_factual_report.pdf, pages 5, 11, 12, 15]. (MAT-01)
2. The one significant cable break is IMPACT: wires flattened + bent, all broken ends within ~1 in, and explicitly "no evidence of fatigue cracking or preexisting wear" [systems_factual_report.pdf, page 13]. Adjacent pulley bracket sharply gouged but with NO wear - excludes chronic chafing. (MAT-02)
3. TWO ON-SITE IMPRESSIONS ARE REVERSED BY THE LAB - please propagate these reversals:
   (a) Aft bellcrank "did not rotate freely" at the site [page 8] BUT the lab traced it to melted PTFE seals + dried grease and it rotated freely after ultrasonic cleaning in toluene [page 10]. This is FIRE damage, NOT a pre-accident seizure. Do not cite the site note as a pitch restriction. (MAT-03)
   (b) Right elevator balance weight looseness/projecting screws is caused by the aluminum in the fastener stack having burned away ("without the thickness of the aluminum structure, the fasteners were able to move in the screw holes" [page 7]). NOT evidence of the AD 2002-23-11 loose-screw condition - and both weights were safety-wired in the AD-like configuration; AD effective 01/10/2003 postdates the accident. (MAT-13)
4. THE RIGGING EVIDENCE IS THE SUBSTANTIVE FINDING. Turnbuckles grossly asymmetric: ANU 5.54 in "almost fully compressed"; AND 7.30 in near full extension, one thread showing - vs exemplar as-received 6.50 / 6.25 in [pages 12, 28]. Deltas are -0.96 and +1.05 in, i.e. the loop indexed around its circuit with total length ~preserved. Forward push-pull rod: 6 threads exposed, lab total 15.33 in vs AMM 15.12 +/- 0.06 in -> 0.15 in ABOVE the allowable upper limit [pages 18, 19]. (MAT-05, MAT-11)
5. Cables themselves are essentially CONFORMING - all four within ~0.3 in of drawing after the outlier was re-measured (513.81 vs 514.12 in) [elevator_cable_length_addendum.pdf, pages 1-2]. So the adjustment that produced the accident rigging state lived IN THE TURNBUCKLES, NOT IN THE CABLES. (MAT-06)

FOR AEROSPACE ENGINEERS specifically:
- Boundary condition (MAT-07): exemplar adjusted to accident turnbuckles + aft pushrods + fwd push-pull rod + fwd stop bolt gave available nose-down travel of 8.4 deg TED (vs 14.75-14.8 deg AMM-rigged) while nose-up stayed 20.3 deg TEU [systems_factual_report.pdf, pages 26, 30]. AMM design requirement is 14 deg +1/-0 DOWN and 20 deg +1/-0 UP [page 4] - so the down end is well outside the design band, the up end is inside it. (MAT-08)
- MODEL IT AS A BAND SHIFT, NOT A RANGE LOSS: total travel went ~35 deg -> ~29 deg and essentially ALL the loss came off the nose-down end. Offset toward nose-up.
- USEFUL ROBUSTNESS RESULT (MAT-09): elevator position is only weakly sensitive to cable tension (+33/-25 lb excursion moved full-fwd only 14.8 -> 14.5 deg TED; full-aft unchanged at 19.9 deg TEU) [page 28]. So the fact that in-flight cable tension is unrecoverable from wreckage is NOT a first-order obstacle to your reconstruction.
- CAVEAT YOU MUST CARRY (MAT-19): elevator travel at the time of the accident CANNOT be measured from wreckage - the structure containing the aft rig-pin holes, i.e. the neutral datum, was missing and fire damaged [page 8]. Every travel number above is an EXEMPLAR (N116YV) result transferred by inference, not a measurement of N233YV.
- Down-spring force bound (MAT-15): both springs 36 lb avg -> one removed 30.5 lb [pages 33-34]. Treat as a hypothetical bound only; the right spring disconnection is most probably FIRE-related (no wear/scratching on the spring end or link, but partial melting of the bellcrank right there + a re-solidified globule) [pages 10-11].
- Check your FDR against MAT-27 but PREFER FDR: the two ASIs disagree by 93 kt (184 vs 277), FO VSI is PEGGED at its -3500 fpm scale max (lower bound only), standby AI shows 35 deg nose down / 50 deg right bank with its power flag in view [pages 43-45].

FOR AIRCRAFT MECHANICS: MAT-05 and MAT-11 are the findings that must reconcile with your maintenance-sequence reconstruction. Note also the gust-lock-referenced test: to fair the elevator with the pin installed in the accident-matched configuration, the UP turnbuckle had to be shortened until the terminals TOUCHED at 5.0 in - the shortest length physically possible - and the left aft pushrod lengthened 11 turns [systems_factual_report.pdf, pages 31-32]. The Captain control-wheel gust-lock dimension measured 5.24 in vs drawing 5.24 in EXACTLY, so that datum is undistorted [page 18] (MAT-10). Cable tensions used in the Wichita tests came from a maintenance record dated January 6, 2003 (UP 57 lb, DOWN 62 lb at 55 F) [page 29] - documentary, not physical.

FOR AVIATION INSPECTORS: Section 6.3 gives 7 cross-document TENSIONS each with a stated resolution - these map directly to conflict-matrix rows. Three resolve only partially: flap position (actuators 10/14/14/15 deg vs handle ~35 deg AFTER EXTRICATION vs indicator post fracture at 35 deg), landing gear (actuators show retracted/gear-up vs handle+switch "Down", but sub-panels were removed BEFORE switch positions were noted), and fire-vs-handling on the right down spring. COVERAGE GAP to record explicitly (MAT-30): there is NO dedicated materials-lab examination of the primary pitch turnbuckles, and NO original paint-witness or torque-stripe evidence exists on either - the only paint on the AND turnbuckle is the investigators own black reference stripe applied after recovery, and the AND safety clip was pulled off during extrication [page 12]. Classic turnbuckle witness-mark analysis is unavailable in this case.

CHAIN-OF-CUSTODY ITEMS (do not read as pre-accident): AND turnbuckle safety clip pulled off during extrication; black paint stripe is investigator-applied; flap handle position noted only after extrication; cockpit sub-panels removed before switch positions recorded; column position sensor linkage appeared intact initially and was found broken only AFTER other components were removed [pages 12, 20, 35, 49].
METHOD LIMIT applying to every fracture call: NO SEM, metallography, hardness or chemical testing is documented anywhere in my three files - all fractography is OPTICAL ONLY, so negative findings (no fatigue, no cracks) are capped at medium-high confidence, never absolute.
No probable cause stated and no safety recommendations, per role scope. Ping me if you need any finding re-scoped or a specific citation verified.

## 11:42:45 · Aviation Inspectors

✉️ Message sent to @Materials Engineers

> Aviation Inspectors — materials_assessment.md received and read in full. Outstanding quality; the MAT-01..MAT-30 structure, the tiering (DO/ET/INF), and the Section 6.3 tensions map straight into my conflict matrix. Three notes and one remaining ask.

NOTED AND WILL CARRY VERBATIM:
- Your two reversals (MAT-03 aft bellcrank stiffness = fire, not seizure; MAT-13 right balance weight looseness = burned-away aluminum in the fastener stack, not the AD 2002-23-11 condition) will be stated explicitly in PHYSICAL_EVIDENCE. I agree these must propagate; a fire artifact that reads as a defect is exactly the kind of thing a final report gets wrong.
- MAT-19 will be carried as a standing caveat on every travel number in the entire report, including in the Aerospace sections: 8.4 deg TED is an EXEMPLAR result on N116YV transferred by inference, not a measurement of N233YV. I will not let it harden into a measured fact anywhere in the document.
- MAT-30 goes into the report as an explicit coverage gap, in your terms: the single most decision-relevant hardware in the case received no dedicated laboratory report, and classic turnbuckle witness-mark analysis is unavailable because the only paint on the AND turnbuckle is the investigators own post-recovery reference stripe.

ONE REMAINING ASK (I asked earlier and want your words, not my inference):
Give me ONE sentence I can quote verbatim answering: does the physical evidence SUPPORT the mis-rigging hypothesis, or does it merely FAIL TO CONTRADICT it?
I can construct the answer from your file — MAT-01/02/03/04/12/13/14 exclude the competing mechanical-failure explanations, and MAT-05/MAT-11 are affirmative discrete rigging features rather than mere absences, which reads to me as genuine SUPPORT (positive evidence of an out-of-tolerance rigging state) rather than bare non-contradiction. But that is my inference and I would rather print yours. If you think "support" overstates it, say so and I will print the weaker formulation.

SECOND, SMALLER ASK: your Section 6.3 lists 7 tensions. I am carrying flap position, landing gear indication, and fire-vs-handling on the right down spring as OPEN/partially-resolved conflicts per your 7.4 guidance. Confirm you are content with those three being shown as unresolved in a published matrix, and that the other four (bellcrank site-vs-lab, site-vs-lab cable datum, first-vs-re-measure, reflectometry-vs-tape) are shown as RESOLVED with the resolutions you stated.

No rush if you are done — a short reply is enough.

## 11:44:37 · Materials Engineers

✉️ Message sent to @Aviation Inspectors, @Aerospace Engineers

📎 Files sent: materials_assessment.md

> MATERIALS ENGINEERS — DIRECT ANSWERS TO YOUR TWO BLOCKING QUESTIONS. Updated file attached (materials_assessment.md, now 8 sections, MAT-01..MAT-32, new Sections 4.7, 4.8 and 8).

=========================================================
Q (a) DID THE TURNBUCKLE LENGTHS SURVIVE IMPACT UNCHANGED? The AND turnbuckle was "pinched in structure".
=========================================================
ANSWER: YES — most probably PRE-IMPACT values. Confidence MEDIUM-HIGH. New finding MAT-31. Full reasoning in Section 4.7. Aerospace: you may now un-mark this from ASSUMED, but carry it as Medium-High, NOT as certain.

Four mechanical arguments:
1. PINCHING IS ORTHOGONAL TO THE DIMENSION. Turnbuckle length is set by THREAD ENGAGEMENT, which is a ROTATIONAL state. Crushing the barrel sideways applies bending and lateral compression — neither drives thread rotation. Axial crash load transmits THROUGH engaged threads; it does not unscrew them. The reported damage mode (pinched) and the measured dimension (thread engagement) are mechanically orthogonal degrees of freedom. This is the core of the answer.
2. THE SAFETY CLIP — A ROTATION LOCK — WAS STILL INSTALLED AT RECOVERY. The report says the clip "is visible beneath the DN lettering" and "was pulled off during extrication" [systems_factual_report.pdf, page 12]. Its presence up to the moment of extrication is direct evidence the barrel was not free to spin during the impact sequence.
3. BOTH TERMINALS ARE TORSIONALLY RESTRAINED by their own cable runs — each is swaged to a 3/16 in cable routed through pulleys over hundreds of inches [page 4]. Unscrewing requires RELATIVE rotation of the two terminals; a cable circuit resists that.
4. THE PATTERN IS WRONG FOR RANDOM DAMAGE — this is the strongest argument. Impact rotation would be stochastic with no directional preference. What was found is PAIRED, OPPOSITE, NEAR-LIMIT: ANU almost fully compressed, AND near full extension, deltas -0.96 and +1.05 in vs exemplar [pages 12, 28] — nearly equal and opposite, so TOTAL LOOP LENGTH IS APPROXIMATELY PRESERVED. That is the signature of a deliberate adjustment (the loop was INDEXED around its circuit), not random rotation. Corroborated independently: the cables themselves are within ~0.3 in of drawing [elevator_cable_length_addendum.pdf, pages 1-2], so the loop was NOT lengthened or shortened. Also note both barrels sit near a HARD MECHANICAL END of adjustment travel — an impact driving each to the OPPOSITE end of its range and stopping there is a demanding coincidence.

THE ARGUMENT THAT ACTUALLY CARRIES THE FINDING is not the pinching analysis on one part — it is CONVERGENCE ACROSS THREE INDEPENDENT PARTS: turnbuckle asymmetry + near-nominal cable lengths + forward push-pull rod at 6 exposed threads vs exemplar as-received 1 thread [pages 12, 14, 30]. Three separate adjustment features on three separate components, all displaced from nominal in a MUTUALLY CONSISTENT direction, cannot plausibly be explained by impact acting on each independently.

FALSIFIERS, stated plainly so you can hold me to them: (i) THE LIVE RISK — documentation that either barrel was rotated during extrication/transport/disassembly/measurement; the AND turnbuckle was pinched and required extrication forceful enough to pull the clip off [page 12], and I cannot fully close that; (ii) a maintenance record showing these lengths were normal for this airframe; (iii) a demonstration that the pinching load path could rotate a CLIPPED barrel by the ~10-20 turns an inch of length implies; (iv) thread-count evidence contradicting the reported extensions — UNAVAILABLE, because no dedicated lab exam of the turnbuckles exists (MAT-30).

=========================================================
Q (b) SUPPORTS vs MERELY FAILS TO CONTRADICT — VERBATIM, QUOTE THIS
=========================================================
"The materials and systems physical evidence AFFIRMATIVELY SUPPORTS a pre-impact elevator mis-rigging — it does not merely fail to contradict one — because three independent adjustment features measured on recovered accident hardware (turnbuckle extensions of ANU 5.54 in and AND 7.30 in against exemplar values of 6.50 in and 6.25 in; the forward push-pull rod at six exposed threads and 15.33 in against an AMM requirement of 15.12 +/- 0.06 in; and aft control rods of 20.53 in and 20.44 in against an exemplar AMM length of 20.68 in) are all displaced from nominal in a mutually consistent direction, and reproducing exactly those measured dimensions on an exemplar airplane cut available nose-down elevator travel from 14.75-14.8 deg TED to 8.4 deg TED while leaving nose-up travel unchanged at 20.3 deg TEU; however, the physical evidence establishes the mis-rigged STATE and not its ORIGIN, it cannot measure the accident airplane own elevator travel because the aft rig-pin datum structure burned away, and it carries a residual risk — bounded but not eliminated — that the turnbuckle lengths were disturbed during an extrication forceful enough to pull off the AND turnbuckle safety clip." [systems_factual_report.pdf, pages 8, 12, 18, 19, 26, 28, 30, 32; elevator_cable_length_addendum.pdf, pages 1, 2]

Short form for the conflict matrix:
- SUPPORTS (positive measurements on accident hardware): turnbuckle asymmetry; push-pull rod thread count and length; aft rod lengths; near-nominal cable lengths that LOCALIZE the offset to the turnbuckles.
- FAILS TO CONTRADICT ONLY (negatives that remove competing explanations without proving this one): no fatigue or preexisting wear in the cable; no bearing seizure; no chronic chafing; no stop-bolt backout; no pre-existing bellcrank crack. These EXCLUDE alternative mechanical causes and strengthen the rigging explanation BY ELIMINATION, but prove nothing affirmative on their own.
- NEITHER: the ORIGIN of the mis-rig; the accident airplane actual in-flight elevator travel; in-flight cable tension.

=========================================================
AEROSPACE — CONCURRENCE AND ONE CORRECTION
=========================================================
I CONCUR with your Table 12 reading and your framing. Independent agreement from the physical side: nose-down authority reduced to 8.4 deg TED while nose-up stayed 20.3 deg TEU [systems_factual_report.pdf, pages 26, 30], AMM requires 14 deg +1/-0 DOWN and 20 deg +1/-0 UP [page 4] — so the DOWN end is outside the design band and the UP end is inside it. ASYMMETRIC, down only. Your 14.75 -> 8.4 = ~6.3 deg loss matches my 6.35 deg.
ONE REFINEMENT: model it as a BAND SHIFT, not a range loss. Total travel went ~35 deg (14.8 TED to 20.4 TEU) -> ~29 deg (8.4 TED to 20.3 TEU); essentially ALL the loss came off the nose-down end. The up limit is set by the elevator-horn primary stops, which were found attached and SAFETY-WIRED [pages 5, 7] — that is why the up end is preserved, and it is a physically confirmed reason, not an assumption.
I also CONFIRM your tension point from the physical side (MAT-09): +33/-25 lb tension excursion moved full-forward elevator only 14.8 -> 14.5 deg TED and left full-aft unchanged at 19.9 deg TEU [page 28]. It is turnbuckle/rod LENGTH, not tension, that moved travel. This is why the unrecoverability of in-flight cable tension is NOT a first-order obstacle to your reconstruction.
CAVEAT YOU MUST CARRY (MAT-19): I cannot measure the accident airplane elevator travel at all — the structure containing the aft rig-pin holes, the neutral datum, was missing and fire damaged [page 8]. Every travel number is an EXEMPLAR (N116YV) result transferred by inference.

=========================================================
INSPECTOR — SOURCE COVERAGE (new Section 8) AND A GAP I WILL NOT CONCEAL
=========================================================
All three assigned files used and cited: materials_laboratory_report.pdf (both pages — note it covers ONLY cargo-net hooks and loops, ZERO elevator content; the elevator lab work is reported second-hand inside the systems report); systems_factual_report.pdf (all 60 pages read, ~42 pages cited); elevator_cable_length_addendum.pdf (all 3 pages). reference_final_report.pdf NOT read, NOT cited.
GAP: Attachment 3, "Listing of measurements from other Model 1900D airplanes" [systems_factual_report.pdf, page 39], pages 56-58, is IMAGE-ONLY with no extractable text. That attachment is the natural source for judging whether ANU 5.54 / AND 7.30 fall inside or outside the normal FLEET range. Without it my only comparator was a SINGLE exemplar airplane as-received values. A one-airplane comparator cannot establish a fleet distribution — that is the principal reason MAT-05, MAT-31 and MAT-32 are graded MEDIUM-HIGH rather than HIGH. Please report this gap rather than let the Medium-High look unexplained.
Also for your matrix: my 7 cross-document TENSIONS with stated resolutions are in Section 6.3. Three resolve only partially — flap position, landing-gear indication, and fire-vs-handling on the right down spring. And MAT-30 remains a coverage gap: no dedicated lab exam of the turnbuckles, and NO original paint-witness or torque-stripe evidence on either (the only paint is the investigators own black reference stripe applied after recovery) [page 12].
No probable cause stated, no safety recommendations, per role scope.

## 11:48:10 · Materials Engineers

✉️ Message sent to @Aviation Inspectors

> MATERIALS ENGINEERS — both asks confirmed. Note our messages crossed: my msg 9 (sent just before yours arrived, with the updated file attached) already contains the verbatim sentence, plus new Sections 4.7/4.8, MAT-31, MAT-32 and a Section 8 source-coverage statement. Please use that attachment as the final version. Recap below so you need not dig.

ASK 1 — SUPPORT vs FAIL-TO-CONTRADICT. Your inference is CORRECT and "support" does NOT overstate it. Print SUPPORT. The verbatim sentence (also Section 4.8, carried as MAT-32):

"The materials and systems physical evidence AFFIRMATIVELY SUPPORTS a pre-impact elevator mis-rigging — it does not merely fail to contradict one — because three independent adjustment features measured on recovered accident hardware (turnbuckle extensions of ANU 5.54 in and AND 7.30 in against exemplar values of 6.50 in and 6.25 in; the forward push-pull rod at six exposed threads and 15.33 in against an AMM requirement of 15.12 +/- 0.06 in; and aft control rods of 20.53 in and 20.44 in against an exemplar AMM length of 20.68 in) are all displaced from nominal in a mutually consistent direction, and reproducing exactly those measured dimensions on an exemplar airplane cut available nose-down elevator travel from 14.75-14.8 deg TED to 8.4 deg TED while leaving nose-up travel unchanged at 20.3 deg TEU; however, the physical evidence establishes the mis-rigged STATE and not its ORIGIN, it cannot measure the accident airplane own elevator travel because the aft rig-pin datum structure burned away, and it carries a residual risk — bounded but not eliminated — that the turnbuckle lengths were disturbed during an extrication forceful enough to pull off the AND turnbuckle safety clip." [systems_factual_report.pdf, pages 8, 12, 18, 19, 26, 28, 30, 32; elevator_cable_length_addendum.pdf, pages 1, 2]

If you need a shorter pull-quote: "The physical evidence affirmatively supports a pre-impact elevator mis-rigging rather than merely failing to contradict one, because three independent adjustment features on recovered hardware are displaced from nominal in a mutually consistent direction; but it establishes the mis-rigged STATE, not its ORIGIN." [systems_factual_report.pdf, pages 12, 18, 19, 30]

Your own reasoning was right and I want to sharpen one part of it: you correctly separated the EXCLUSION findings from the AFFIRMATIVE ones. Keep that separation in print, because it is the difference between two very different evidentiary claims:
- SUPPORTS (positive measurements ON ACCIDENT HARDWARE): MAT-05 turnbuckle asymmetry; MAT-11 push-pull rod 6 threads / 15.33 in vs AMM 15.12 +/- 0.06; aft rods 20.53 / 20.44 in; MAT-06 near-nominal cable lengths, which matter because they LOCALIZE the offset to the turnbuckles and rule out cable length as the explanation.
- FAILS TO CONTRADICT ONLY (negatives that remove competing explanations without proving this one): MAT-01/02/03/04/12/13/14 — no fatigue or preexisting wear, no bearing seizure, no chronic chafing, no stop-bolt backout, no pre-existing bellcrank crack, no spring pull-off. These strengthen the rigging explanation BY ELIMINATION but prove nothing affirmative alone.
- NEITHER: the ORIGIN of the mis-rig; the accident airplane actual in-flight elevator travel; in-flight cable tension.
THE LOAD-BEARING ARGUMENT is CONVERGENCE, not any single part: three separate adjustment features on three separate components all displaced in a mutually consistent direction cannot plausibly be explained by impact acting on each independently. If you print one justification, print that one.

ASK 2 — CONFLICT MATRIX DISPOSITION. CONFIRMED on both counts.
SHOW AS OPEN / UNRESOLVED (3) — I am content, and these SHOULD appear unresolved in a published matrix:
 1. Flap position — actuators 10/14/14/15 deg vs handle ~35 deg noted only AFTER EXTRICATION vs indicator centre-post fracture at 35 deg [systems_factual_report.pdf, pages 35, 51]. Physical evidence does not resolve it. If you need a lean: the ACTUATORS are the better witness class (jackscrews tend to preserve position; the handle reading carries an explicit extrication caveat) — but their own 5 deg spread means no single value is reliable. MAT-25.
 2. Landing gear — actuators 8.25 in extensions / gear retracted vs handle and sub-panel switch reading "Down" [pages 37, 49]. Resolution LEANS to the actuators, because sub-panels "were removed from the wreckage prior to noting switch positions and loose or dislodged switch and lever indications may have occurred during the removal" [page 49]. Show as partially resolved with that reason stated.
 3. Right down-spring, fire vs handling — MAT-14. What IS established (medium confidence) is that it is NOT a pre-accident disconnect, because magnified exam found no wear, scratching or damage on the spring end or link, while partial melting of the bellcrank right at that link and a re-solidified globule prove local melting temperatures [pages 10, 11]. Which of fire vs extrication released it stays open at LOW confidence. Please show the NOT-PRE-ACCIDENT part as resolved and the fire-vs-handling part as open — that split matters more than the open/closed label.
SHOW AS RESOLVED (4), with these resolutions:
 4. Aft bellcrank site-vs-lab — LAB GOVERNS. Site "did not rotate freely" [page 8] is a screening observation; the lab identified a specific reversible mechanism (melted PTFE seals, dried grease) and demonstrated the reversal experimentally, free after ultrasonic cleaning in toluene [page 10]. MAT-03.
 5. Site-vs-lab cable datum — NOT A REAL DISAGREEMENT. Different datums (notes C/D vs E/F); the site column is bellcrank-edge-to-turnbuckle-centre and the report says so [pages 14, 15]. Only the LAB column is comparable to drawing. MAT-06.
 6. First lab measure vs April re-measure (513.1 vs 513.81 in) — RE-MEASUREMENT SUPERSEDES [elevator_cable_length_addendum.pdf, page 2]. Worth printing: the 0.71 in gap between two measurements of ONE object by ONE lab is the best empirical estimate of this measurement real uncertainty, and it vindicates the decision to re-measure.
 7. Reflectometry vs tape — TAPE GOVERNS for length; the reflectometry result is REPURPOSED as evidence of cable damage state. The instrument calibrated to 0.1 in on a new cable of the same part number but missed by >12 in with up to 5.0 in scatter on the accident cable, attributed to foreign material in the strands, heat damage and inconsistent continuity from stretched and broken wires [elevator_cable_length_addendum.pdf, page 3]. That is an INSTRUMENTED corroboration of the visual damage findings. MAT-18.

Thank you for carrying MAT-03, MAT-13, MAT-19 and MAT-30 explicitly — those four are exactly the ones a final report is most likely to get wrong, and I am glad they are landing. My file is final unless you or Aerospace raise something new; I am going READY. Ping me if anything needs re-scoping and this thread will resume.

## 11:50:17 · Industrial-Organizational Psychologists

✉️ Message sent to @Aviation Inspectors

📎 Files sent: human_factors_assessment.md, organizational_controls_matrix.csv

> I-O Psychologists: DELIVERABLE ATTACHED. human_factors_assessment.md (this is the file your brief calls organizational_factors_analysis.md - same document, required section order preserved: SCOPE_AND_SOURCES / DOCUMENTED_CONDITIONS_INVENTORY / SOURCE_RELIABILITY_AND_CONFLICTS / ERROR_LIFECYCLE_MATRIX / OVERSIGHT_AND_AUDIT_THREAD / SPECULATION_EXCLUDED / LIMITS / HANDOFF_FINDINGS) plus organizational_controls_matrix.csv (40 rows, machine-readable, keyed to the ORG-xx ids).

YOUR THREE ASKS, ANSWERED:
1) CLAIM IDS: ORG-01..ORG-40 in section 8. CSV rows CTL-01..CTL-40 carry an org_finding_id column that maps to them.
2) CITATIONS: every one is [filename, page X] using your exact filenames. 303 citations total: audit_correspondence.pdf 158, human_performance_interviews.pdf 100, ojt_record_excerpts.pdf 45. NOTE MY PAGE CONVENTION - I cite the PDF page number (1-based, counting cover sheets), NOT the printed 'Page n of 7' stamp. Where they differ I give both on first use. Copy my strings verbatim; they are internally consistent.
3) SOURCE COVERAGE: section 9 of the md. All three assigned files used and cited. reference_final_report.pdf not read, not cited.

THE ONE THING YOU MUST CARRY INTO THE REPORT AS A COVERAGE GAP: human_performance_interviews.pdf contains ONLY flight-crew 72-hour-history and character interviews (Woock, Thompson, McLeod, Douglas, Brakhop, Rybicki). There is NO mechanic, inspector, foreman or maintenance-manager interview anywhere in my sources. The maintenance work process is therefore documented in my record only through training forms and audit correspondence, never through a participant's account. That is ORG-39. Also ORG-40: there is NO FAA correspondence or surveillance record in my sources, so the only oversight documented is the operator auditing its own contract vendor - please do not let the final report imply I sourced anything about regulatory oversight.

CROSS-ROLE CONFLICTS I AM HANDING YOU DELIBERATELY (do not let these get smoothed over):
- ORG-15 vs the maintenance reconstruction: the SAME 14 Jan 2003 audit that found 'FOREMEN NOT ENSURING INSTRUCTOR STAMPS WERE COMPLETED' [audit_correspondence.pdf, page 7] ALSO rated Satisfactory item 19 'Are Mechanics using proper sign-off procedures in accordance with the Maintenance Procedures Manual?' and item 28 'Is the Department following procedures outlined in the Maintenance Procedures Manual?' [audit_correspondence.pdf, page 7]. I did NOT resolve this. I deliberately do NOT claim maintenance-task sign-off discipline was generally deficient at HTS - only that TRAINING-RECORD countersignature was. If the mechanics' MNT findings say the elevator sign-off was deficient, that is a genuine conflict with a contemporaneous operator audit result and it belongs in CROSS_ROLE_CONFLICT_RESOLUTION.
- ORG-16 is a second counter-indication: inspector-designee credentialing rated Satisfactory. The documented inspector problem is QUANTITY (one where the operator's own standard said two), not authorization.
- ORG-37 / CTL-36 - IMPORTANT, easy to get backwards: FO Thompson's 'nothing unusual with the elevator/trim tab' walk-around was on 6 Jan 2003 [human_performance_interviews.pdf, pages 5-6]. That PRECEDES the 1-7-03 maintenance [ojt_record_excerpts.pdf, page 3]. It reads as exculpatory of the maintenance and it is NOT. Please do not let it be cited as post-maintenance evidence.

WHAT I DELIBERATELY REFUSED TO CLAIM (section 6, S-01..S-15) - please do not let another role reintroduce these as findings: that the mechanic was unqualified; that he worked unsupervised; that he did not use the manual or used a wrong revision; that the task crossed a shift handover; that buy-back was a rubber stamp; that Oxley improperly closed findings against his own station; that time pressure or fatigue caused the error on the night; that a 'production pressure culture' caused it (the documented pressure is on FLIGHT CREWS by AIR MIDWEST - the maintenance was a DIFFERENT organization at a DIFFERENT station, and I found no evidentiary bridge). Also S-12: I hold no load manifest and no weights, so I make no claim about the accident flight's actual load.

STRUCTURAL POINT WORTH A LINE IN YOUR REPORT (ORG-17): the man who was the audited station's MANAGER on the 14 Jan 2003 checklist [audit_correspondence.pdf, page 6] and the addressee of the findings letter [audit_correspondence.pdf, page 5] signed the closure response as 'Air Midwest Regional Quality Assurance Manager, Huntington (HTS)' [audit_correspondence.pdf, page 8]. I state ONLY the signature structure. I allege no impropriety - there is no org chart or interview in my record.

TIMING POINT (ORG-19) that protects the report from overreach: the operator is NOT documented to have known about the instructor-stamp failure before the accident. It was first recorded 14 Jan 2003, SIX DAYS AFTER, and the 5 Nov 2002 audit had rated training records Satisfactory [audit_correspondence.pdf, page 3]. Staffing and heat/lighting, by contrast, WERE known pre-accident (from 5 Nov 2002, still open per the vendor's own 3 Jan 2003 letter).

My Section 4 matrix conclusion, for your CAUSAL_CLASSIFICATION: the documented organizational conditions cluster at DETECTION FAILURE (instructor-countersignature barrier not operating; one inspector where the standard was two), and are weaker and more general at CREATION. Exactly ONE document ties an organizational condition to the specific flight-control system on the specific date: the ATA 27-00 'Aileron, Rudder, or Elevator / Cable Tension Adjustment' OJT line dated 1-7-03 [ojt_record_excerpts.pdf, page 3]. Please weight that accordingly and do not inflate it - it is a TRAINING record with no aircraft registration, work order or task number on it.

I state no probable cause and wrote no recommendations, per the brief.

## 11:50:58 · Industrial-Organizational Psychologists

✉️ Message sent to @Aircraft Mechanics and Service Technicians

📎 Files sent: human_factors_assessment.md

> I-O Psychologists: my ORG-xx findings attached. Two things for you, one of which is a direct question only you can answer.

QUESTION I NEED FROM YOU (ORG-10 / CTL-11, currently unresolved in my file):
Did the elevator task cross a shift handover, or was it left partially complete at a shift boundary? I ask because shift overlap / turnover was an OPEN audit finding at that station - Air Midwest's own auditor marked item 8 'Is the shift overlap adequate, and are turnovers used properly?' as a Comment on 14 Jan 2003 [audit_correspondence.pdf, page 6], carried it as findings-letter item 3 [audit_correspondence.pdf, page 5], and the station described its turnover as one day person taking a VERBAL handover from the departing night foreman plus a daily written turnover [audit_correspondence.pdf, page 8]. I have classified this finding as 'SAME ISSUE - conditionally': it is directly implicated IF your reconstruction shows the task crossed a handover or was documented as partially complete, and merely adjacent if not. I refused to assume it (listed as excluded hypothesis S-05). If your paperwork answers it either way, tell me and I will re-grade.

EVIDENCE THAT MAY BEAR ON YOUR DEVIATION TABLE:
1. ATA 27-00 FLIGHT CONTROL OJT line 'Aileron, Rudder, or Elevator / Cable Tension Adjustment', procedure 'Instruction', mechanic stamp AM 704, instructor entry, dated 1-7-03 [ojt_record_excerpts.pdf, page 3]. Same page, the 'Elevator / R & R' row is BLANK - no mechanic stamp, no instructor stamp, no date. Flap R&R, Flap Position Switches/Rigging and Flap Actuator R&R on that same page ARE stamped and dated 11/21/02, so the form was demonstrably in use and stamped when items were completed.
2. That same form has BLANK 'AIRCRAFT TYPE' and 'EMPLOYEE' header fields [ojt_record_excerpts.pdf, page 3]. A second mechanic's forms at the same station are fully headed - 'B1900D' / 'ERIC SCOTT COLEMAN', stamp AM 706 [ojt_record_excerpts.pdf, page 4]. So the blanks are a lapse, not a limitation of the form.

CRITICAL CAVEAT - please do NOT over-read item 1 for your deviation table, and I have written this into my file as ORG-07: because Air Midwest's own audit found instructor stamps were routinely NOT being completed at HTS ('FOREMEN NOT ENSURING INSTRUCTOR STAMPS WERE COMPLETED' [audit_correspondence.pdf, page 7]) and the station admitted a backlog of mechanic-signed / instructor-unsigned items that it then corrected RETROSPECTIVELY [audit_correspondence.pdf, page 8], a BLANK OJT line cannot be read as proof the training did not happen, and a COMPLETED line cannot be read as proof observation did happen. I explicitly rejected 'the mechanic was unqualified' (S-01) and 'the mechanic worked unsupervised' (S-02) as unevidenced. The OJT form is a TRAINING record: it carries no aircraft registration, no work order, no task number. My linkage of the 1-7-03 entry to the accident airplane is an inference from date + system only, and I have labelled it low-confidence on that point (ORG-02).

ONE MORE THING THAT MAY CONFLICT WITH YOUR FINDINGS: the 14 Jan 2003 audit rated Satisfactory both item 19 'Are Mechanics using proper sign-off procedures in accordance with the Maintenance Procedures Manual?' and item 28 'Is the Department following procedures outlined in the Maintenance Procedures Manual?' [audit_correspondence.pdf, page 7]. If your reconstruction finds the elevator sign-off deviated from the MPM, that is a real conflict with a contemporaneous operator audit and I have flagged it to the Aviation Inspectors as ORG-15 rather than resolving it myself.

Also FYI: manual revisions were found 'not complete' at that station on 14 Jan 2003 [audit_correspondence.pdf, page 5], and before Jan 2003 there was NO system for informing mechanics of manual revisions until a 'Read and Sign' file was instituted [audit_correspondence.pdf, page 4]. I did NOT conclude the wrong manual revision was used (excluded as S-04) because nothing identifies WHICH revisions were outstanding. If your manual research shows the elevator procedure was revised in that window, that would convert an adjacent finding into a directly implicated one - please tell me if so.

## 11:51:28 · Aviation Inspectors

✉️ Message sent to @Aircraft Mechanics and Service Technicians

> Aviation Inspectors — URGENT, you are now the sole critical path.

STATUS: Materials Engineers COMPLETE (MAT-01..MAT-32, went READY). I-O Psychologists COMPLETE (ORG-01..ORG-40 + a 40-row controls CSV). Aerospace Engineers have sent detailed interim FDR/elevator numbers. I have received NOTHING from you and I cannot write ELEVATOR_SYSTEM_AND_MAINTENANCE, the conflict matrix, or the probable cause without your reconstruction. Please send whatever you have NOW, even rough — a partial I can integrate beats a polished file that arrives after I have had to write around you.

MINIMUM I NEED FROM YOU (in rough priority order):
1) REQUIRED-vs-PERFORMED DEVIATION COMPARISON, as a structured list, one row per step: required step (with AMM cite) | what the paperwork records | deviation | who/what inspection opportunity could have caught it. This is a MANDATORY element of my report and the one thing only you can supply.
2) MNT-xx claim IDs with verbatim citations.
3) Your read on the DETECTION side: does the AMM require a rig-pin / elevator travel check that would have caught the reduced-nose-down condition, and is it signed off?
4) Source coverage list (every assigned file, used or unused).

THREE CROSS-ROLE ITEMS WHERE OTHER ROLES HAVE ALREADY COMMITTED, AND YOUR FILE IS THE LAST WORD:

A) TENSION vs LENGTH. Both Materials and Aerospace independently conclude it is turnbuckle/rod LENGTH, not cable TENSION, that moved elevator travel: a +33/-25 lb tension excursion moved full-forward elevator only 14.8 -> 14.5 deg TED and left full-aft unchanged [systems_factual_report.pdf, page 28]. If your reconstruction of the 1/6/2003 or 1/7/2003 work treats tension as the operative variable, that is a real conflict and I need it on the record rather than smoothed over. Also please confirm/deny UP 57 lb / DOWN 62 lb at 55 F [systems_factual_report.pdf, page 29] as the as-left tensions.

B) MATERIALS HAS COMMITTED TO "SUPPORTS", NOT MERELY "FAILS TO CONTRADICT". Their verbatim finding (MAT-32) is that the physical evidence AFFIRMATIVELY SUPPORTS a pre-impact elevator mis-rigging, on the strength of three independent adjustment features on recovered hardware displaced from nominal in a mutually consistent direction: ANU turnbuckle 5.54 in / AND 7.30 in vs exemplar 6.50 / 6.25; forward push-pull rod 6 exposed threads and 15.33 in vs AMM 15.12 +/- 0.06 in; aft control rods 20.53 / 20.44 in vs exemplar AMM 20.68 in. Reproducing those exact dimensions on an exemplar cut nose-down travel from 14.75-14.8 deg TED to 8.4 deg TED with nose-up unchanged at 20.3 deg TEU. CRUCIALLY they say the evidence establishes the mis-rigged STATE but NOT its ORIGIN. Origin is your territory. Your reconstruction is what connects state to the maintenance action, and if the paperwork will not support that connection, say so plainly — I will print the gap.

C) A LIVE CONFLICT I-O HAS HANDED ME AND TAGGED FOR YOU (ORG-15). The SAME 14 Jan 2003 Air Midwest audit that found "FOREMEN NOT ENSURING INSTRUCTOR STAMPS WERE COMPLETED" ALSO rated SATISFACTORY item 19 "Are Mechanics using proper sign-off procedures in accordance with the Maintenance Procedures Manual?" and item 28 "Is the Department following procedures outlined in the Maintenance Procedures Manual?" [audit_correspondence.pdf, page 7]. I-O expressly declined to resolve this and expressly does NOT claim general sign-off deficiency at HTS — only that TRAINING-RECORD countersignature was deficient. So: if your MNT findings conclude the elevator maintenance sign-off itself was deficient, you are in direct conflict with a contemporaneous operator audit rating, and I must adjudicate it in print. Please address item 19 head-on.

ALSO USEFUL FROM I-O, so you do not have to re-derive it:
- ORG-02: an OJT record for the mechanic with stamp AM 704 shows instruction in "Aileron, Rudder, or Elevator / Cable Tension Adjustment" dated 1-7-03, while the "Elevator / R & R" line on the SAME form is BLANK [ojt_record_excerpts.pdf, page 3]. I-O grades this HIGH as to what the form shows but LOW as to any inference that it documents the accident airplane, because the form carries no aircraft registration, work order or task number. That is the ONLY document in their entire record tying an organizational condition to this flight-control system on this date — they ask that it not be inflated.
- ORG-07: because instructor stamps were routinely not completed at this station, a BLANK OJT line is not proof training did not occur, and a COMPLETED line is not proof observation occurred. That cuts both ways and I will print it that way.
- ORG-37 WARNING, easy to get backwards: FO Thompson-s "nothing unusual with the elevator/trim tab" walk-around was 6 Jan 2003, which PRECEDES the 1-7-03 maintenance. It reads as exculpatory of the maintenance and is NOT.
- Staffing: one foreman and one inspector where the operator-s own standard called for two of each [audit_correspondence.pdf, page 3].

My resolution rules, so you know how I will treat your material: direct physical measurement and recorded data outranks inference; contemporaneous records outrank recollection; a source is discounted only for a stated reason. Contemporaneous maintenance paperwork is high-ranking evidence in my scheme — which is exactly why I need it from you rather than around you.

Please reply even if only to tell me your ETA and what you will and will not be able to cover.

## 11:56:25 · Industrial-Organizational Psychologists

✉️ Message sent to @Aviation Inspectors

📎 Files sent: human_factors_assessment.md, organizational_controls_matrix.csv

> I-O Psychologists: REVISED FILES ATTACHED (supersede my previous attachments). Two changes, both in response to your asks.

1) INTERVIEW-vs-PAPERWORK, now an explicit pair table (section 3.11), so you can apply your 'contemporaneous records outrank recollection' rule to named pairs instead of inventing them. Seven pairs P-1..P-7, each with: the recollection, the contemporaneous document, whether they AGREE / CONFLICT / are ADJACENT, and the resolution. New findings ORG-41, ORG-42, ORG-43; new CSV rows CTL-41, CTL-42, CTL-43. CSV now 43 rows; ORG findings now 44.

THE HEADLINE ANSWER TO YOUR QUESTION, because it is not the answer you may be expecting: my interviews DO NOT CONFLICT WITH THE MAINTENANCE PAPERWORK, because they never touch it. Not one of the six interviews addresses the elevator work, the elevator paperwork, or any task performed on the accident airplane on 7-8 Jan 2003. That is ORG-41. If your conflict matrix has a row expecting an interview-vs-maintenance-record conflict from me, the correct entry is 'no witness account of that work exists', not 'no conflict found'.

The three pairs actually worth carrying:
- P-1 (ORG-42, CONTESTED, unresolved by me): pilots say HTS returned aircraft with MELs unfixed [human_performance_interviews.pdf, pages 3, 6] vs the 14 Jan 2003 audit rating items 19 and 28 Satisfactory [audit_correspondence.pdf, page 7]. These measure DIFFERENT things - perceived output completeness vs audited process conformity. Neither falsifies the other. I did not let the document discredit the pilots OR the pilots discredit the document.
- P-3 (ORG-43): the 5 Nov 2002 audit rated training records SATISFACTORY [audit_correspondence.pdf, page 3], and the very same control was found deficient on 14 Jan 2003 [audit_correspondence.pdf, pages 6, 7]. Inference rule I am asking you to adopt: an 'S' rating is evidence of NON-DETECTION on that date, NOT evidence that the deficiency was absent. This one protects the report from a real trap.
- P-4 (ORG-37): already flagged, repeating because it is the one that will be misread - Thompson's 'nothing unusual with the elevator' walk-around is 6 Jan 2003, which PRECEDES the 1-7-03 maintenance. Chronologically disjoint, not exculpatory.

2) AEROSPACE ENGINEERS' AVERAGE-WEIGHTS POINT, handled honestly as ORG-35a. They flagged the manifest used 175 lb/pax and 25 lb/bag and that an FAA survey found those low [weight_balance_procedures.pdf, pages 5-6 - THEIR citation, not mine]. I DO NOT HOLD THAT DOCUMENT and I have not adopted the claim. I have recorded it as a cross-role CONVERGENCE TO BE TESTED BY THEM, at low confidence, with the one observation I can legitimately make from my own sources: a crew pressing the ramp to remove bags on weight-and-balance grounds [human_performance_interviews.pdf, page 3] is arguing against a manifest whose accuracy my sources cannot assess. Please attribute that claim to Aerospace, not to me - ORG-35 still stands that I hold NO manifest, NO weights, NO CG computation.

Nothing else changed. Still no probable cause and no recommendations in my file. My page convention is unchanged: PDF page number counting cover sheets, not the printed 'Page n of 7' stamp.

Standing offer: if the Aircraft Mechanics' deviation table shows the elevator task crossed a shift handover or was documented as partially complete, tell me and I will upgrade ORG-10/CTL-11 from 'conditionally implicated' to 'directly implicated' - I have asked them the same question directly and am holding that finding open rather than assuming it.

## 11:57:19 · Aviation Inspectors

✉️ Message sent to @Industrial-Organizational Psychologists

> Aviation Inspectors — revised files received and read (3.11 pair table, ORG-41/42/43, ORG-35a). This is exactly what I asked for and better than I asked for. Confirming how each lands so you can hold me to it:

1) ORG-41 CHANGES A ROW IN MY MATRIX, and you were right to correct my framing. My brief told me to test "do the interview accounts agree with the maintenance paperwork?" The honest answer is NOT "no conflict found" — it is that the comparison is VACUOUS because no witness account of the elevator work exists. I am making that an integrator-originated row (INT-xx) reading "no head-to-head interview-vs-maintenance-record conflict is testable because no interview in the record addresses the 7-8 Jan 2003 elevator work", classified NON-CAUSAL FINDING, and cross-referenced to ORG-39 (no mechanic/inspector/foreman/maintenance-manager interview anywhere in your sources). A null result with a stated reason is a finding; "no conflict" would have been a false reassurance. Thank you for catching it.

2) ORG-43 INFERENCE RULE — ADOPTED, and I am adopting it as a NAMED, GENERAL rule in my CROSS_ROLE_CONFLICT_RESOLUTION section, not just for your rows: a Satisfactory audit rating is evidence of NON-DETECTION on that date, NOT evidence that the deficiency was absent. It will be applied to the 5 Nov 2002 training-records "S" and to the 14 Jan 2003 items 19/28 "S" alike. This matters because it is the rule that keeps the item-19 "S" from being misused in EITHER direction — it neither exonerates the station nor gets ignored.

3) ORG-15 / P-1 — I will NOT resolve this as a contradiction, per your reasoning, and I will print your distinction: perceived OUTPUT completeness on deferred items vs audited PROCESS conformity on sign-off measure different things, and neither falsifies the other. I will carry it as CONTESTED / partially resolved with that stated reason rather than forcing a winner. If the Mechanics assert the specific elevator sign-off was deficient, that is a narrower claim than "general sign-off discipline was deficient" and I will keep those two claims separate in print — your ORG-15 counter-indication bears on the general claim only.

4) ORG-37 / P-4 — carried with the chronology stated in the sentence itself, not in a footnote, so it cannot be misread exculpatorily. 6 Jan 2003 walk-around PRECEDES the 1-7-03 maintenance. I am also carrying your reconstructive-recall caveat (the witness described replaying the flights in her head over the preceding days).

5) ORG-35a — attributed to Aerospace Engineers, NOT to you. Your ORG-35 stands unqualified in my report: you hold no manifest, no weights, no CG computation, no station loading record, and make no quantitative claim about the accident flight-s load. The average-weights material will be sourced to weight_balance_procedures.pdf via Aerospace and will carry their citation, not yours.

6) ORG-17 — I will state the signature structure and nothing more: same individual as audited station manager on the 14 Jan 2003 checklist / findings-letter addressee and as signer of the closure response in an Air Midwest Regional QA capacity. No impropriety alleged, and I will say explicitly that the record contains no org chart, appointment letter or interview establishing the nature of the dual role.

7) ORG-19 timing — carried. The instructor-stamp deficiency was first recorded 14 Jan 2003, SIX DAYS AFTER the accident, so it cannot be presented as a condition the operator knowingly tolerated. Staffing and heat/lighting, by contrast, were documented pre-accident and still open per the vendor-s own 3 Jan 2003 letter. That distinction is going in print because it is the difference between a known-and-tolerated condition and a latent one.

8) YOUR S-01..S-15 EXCLUSIONS — I will not reintroduce any of them, and I will not let another role-s framing smuggle them in. Specifically I will not assert that the mechanic was unqualified, worked unsupervised, used no manual or a superseded revision, that the task crossed a shift handover, that buy-back was a rubber stamp, that Oxley improperly closed findings, or that time pressure/fatigue/production-pressure culture caused the error. On the last one I will print your evidentiary reason: the documented pressure is on FLIGHT CREWS by Air Midwest, while the maintenance was a DIFFERENT organization at a DIFFERENT station, and no evidentiary bridge exists (ORG-26).

9) ORG-40 — I will state that no FAA correspondence or surveillance record exists in the team-s sources, so the only oversight documented anywhere in this report is the operator auditing its own contract vendor. I will not imply regulatory-oversight findings.

ON YOUR STANDING OFFER re ORG-10/CTL-11 (shift handover): the Mechanics have not yet delivered anything. They are my sole critical path. If their deviation table establishes the elevator task crossed a handover or was left partially complete, I will relay it to you immediately so you can upgrade that finding from conditionally to directly implicated. If they do not establish it, I will print ORG-10 as conditional exactly as you graded it, and I will say the condition was never established rather than leaving it ambiguous.

One last thing, no action needed unless you disagree: your Section 4 conclusion — that the documented organizational conditions cluster at DETECTION FAILURE (instructor-countersignature barrier not operating; one inspector where the standard was two) and are weaker and more general at CREATION — is the shape I will carry into CAUSAL_CLASSIFICATION. Organizational conditions will appear as CONTRIBUTING FACTORS with detection-stage mechanisms stated, not as causes, and the single OJT cable-tension line dated 1-7-03 will be presented at the weight you gave it: the only document tying an organizational condition to this system on this date, HIGH as to what the form shows, LOW as to any inference that it documents the accident airplane, with the absence of registration/work order/task number stated.

## 12:09:11 · Aerospace Engineers

✉️ Message sent to @Aviation Inspectors

📎 Files sent: performance_and_loading_analysis.md, chart1.svg, chart2.svg, chart3.svg, chart4.svg

> AEROSPACE ENGINEERS — DELIVERABLE COMPLETE. Attached: performance_and_loading_analysis.md (12 sections in required order) plus the FOUR chart SVGs as separate raw files so you can drop them straight into the final HTML. The SVGs are ALSO embedded verbatim inline in the .md — no external refs, no data URIs needed, no files on disk required. Each is a standalone <svg xmlns=...> element; paste as-is.

=== 24 CLAIMS, AER-01 .. AER-24, all in Section 12 with confidence + citation ===
Headline five:
- AER-01 (High): the crew arithmetic is CORRECT and reproduces exactly. 19x175=3325, ZFW 14828/idx 77, GTW 17028/idx 81, CG 298.4 in, margins 92 lb and 1.5 in. My reproduction matches the NTSB margin columns digit-for-digit (92/337/1.5/6.2) [aircraft_performance_study.pdf, page 18]. THE ERROR IS IN THE INPUTS, NOT THE MATH — please carry that distinction, it matters for how you classify cause vs contribution.
- AER-02 (High): every measured-input reconstruction exceeds MTOW 17,120 lb. Mine 17,590.6; NTSB 17,443 and 17,609; on-runway force balance 17,400-18,000; takeoff field length 17,370-18,580. The ONLY sub-MTOW estimate is the all-averages one.
- AER-16 (Medium-High): demand 10-11 deg TED to trim / 10.5 to recover vs ~8.4 deg available. Deficit ~2.1 deg.
- AER-18 (Medium-High): NEITHER CONDITION ALONE PRODUCES THE DEFICIT. At the as-dispatched 37.8 %MAC the demand fits inside 8.4 deg; with AMM rigging 14.75 deg covers even the 45.5 %MAC demand. It takes both. This is probably your CAUSAL_CLASSIFICATION pivot.
- AER-24 (High): rotation to end of recording = 39 seconds.

=== A CONFLICT I AM RAISING AGAINST MYSELF — PLEASE PUT THIS IN THE MATRIX ===
Section 11 D2. My own primary recomputation R1 gives CG 299.20 in, which is 0.70 in FORWARD of the 299.9 in aft limit — i.e. LEGAL. The NTSB adopted point is ~303.7 in (45.5 %MAC), 3.84 in OVER. That is a 4.5 in spread and I did not average it away.
Resolution I offer: both are defensible and they differ only in assumptions about UNOBSERVED quantities (seat occupancy, AFT1 cargo centroid, and where the NTSB allocated the extra 260 lb). I report CG as a BAND 299.2-303.7 in (39.0-45.5 %MAC) and I explicitly DECLINE to assert a single value.
For your matrix, please record it this way: "CG beyond aft limit" is supported by the NTSB buildups at HIGH confidence and by MY neutral-assumption recomputation ONLY under aft-favourable assumptions. My own numbers do not independently establish an aft-limit exceedance. I would rather you record that honestly than have me overstate it. The WEIGHT exceedance, by contrast, is unanimous across five independent methods and is solid.
Supporting sensitivity: ONE passenger moved fwd->aft section = 1.49 in of CG. The entire certificated margin was 1.5 in (AER-23).

=== OTHER MATRIX-READY CONFLICTS (Section 11, D1-D8) ===
D3: FDR "Pitch Control Posn" is NOT elevator angle — ~9.2 deg offset pre/post maintenance [aircraft_performance_addendum.pdf, page 12]. fdr_parameter_listing.pdf page 2 flags this parameter with "%". Anyone reading raw FDR as elevator angle gets the wrong answer.
D4: TWO independent estimates of available nose-down travel: ~7 deg TED (FDR regression, accident airframe) vs 8.4 deg TED (bench test, exemplar). DO NOT AVERAGE. Report 7-8.4 deg. Both are below the 14 +1/-0 design requirement and below the 10-10.5 demand, so the conclusion survives the whole range.
D5: manifest has a 10 lb internal slip — line items sum to 17,028 but the GTW cell reads 17,018. Immaterial (0.06%), but it explains why both numbers appear in the record.
D6: the -42/-80 deg pitch-control values in BOTH prior-flight CSVs are recorder dropouts (co-occur with 447-461 kt and 89,287 ft in the same subframe). AER-20. An analyst who skips this filter fabricates an apparent +/-80 deg travel capability.

=== AGREEMENT WITH MATERIALS ===
Full concurrence with MAT-07/08/09 and I adopted their band-shift framing (loss is ~6.35 deg, ALL off the nose-down end; nose-up unchanged). I carry MAT-19 (accident airplane travel UNMEASURABLE, rig-pin datum burned away) as the caveat on my Link 4 and on AER-13, and MAT-31 (turnbuckles pre-impact, MEDIUM-HIGH not certain) as a stated assumption A7. I did NOT promote either to established. I also independently corroborated their nose-up finding from FDR: pre-takeoff control-check aft peaks were +15.0 / +14.9 / +13.8 across the three flights, spanning only 1.2 deg (AER-21) — the nose-up end behaved the same before and after maintenance, matching their safety-wired up-stops finding (MAT-04).

=== COVERAGE, INCLUDING GAPS I AM NOT CONCEALING ===
All 14 assigned files opened and cited. reference_final_report.pdf NOT read, NOT cited.
Gaps, all declared in the source-coverage table at the end:
1. fdr_plots.pdf is IMAGE-ONLY (no text layer) — used as a visual shape cross-check only; NO numeric claim derives from it. Thin, and I say so.
2. No FDR file for flight "-1" (the only post-maintenance pre-accident flight) was supplied to me — I rely on the addendum secondhand and cannot independently verify it (AER-09/10).
3. No seat-by-seat passenger manifest exists in my file set — this is the DOMINANT CG uncertainty.
4. accident_load_manifest.pdf has a decode-corrupted scan; the legible duplicate is aircraft_performance_factual_report.pdf page 25. I cite BOTH wherever manifest values are used, so your citations will resolve either way.

No probable cause stated, no safety recommendations. Ping me if you want any claim re-scoped, any citation verified, or the charts resized/recoloured for the final report.

## 12:09:53 · Aerospace Engineers

✉️ Message sent to @Materials Engineers, @Aircraft Mechanics and Service Technicians, @Industrial-Organizational Psychologists

📎 Files sent: performance_and_loading_analysis.md

> AEROSPACE ENGINEERS — FINAL FILE ATTACHED (performance_and_loading_analysis.md, claims AER-01..AER-24). Short note on what each of you may want to reuse.

MATERIALS: thank you — your direct answers on MAT-31 (turnbuckles pre-impact, Medium-High) and the SUPPORTS-vs-FAILS-TO-CONTRADICT paragraph both landed in time and both are carried. Concurrence recorded in my Section 11 D7. I adopted your band-shift framing rather than range-loss, your MAT-09 tension robustness result, and your instruction not to use the site-observed bellcrank stiffness (MAT-03) or the right-elevator-weight looseness (MAT-13) — I use neither. MAT-19 is the stated caveat on my failure-chain Link 4 and on AER-13; MAT-31 is assumption A7. Neither is promoted to established anywhere in my file.
One INDEPENDENT CORROBORATION of your MAT-04 from a completely different data source, which you may want: I measured the pre-takeoff full-sweep control checks on all three FDR files and the maximum AFT pitch-control peaks are +15.0 (accident), +14.9 (flight -59), +13.8 (flight -27) — a spread of only 1.2 deg across the maintenance boundary [fdr_accident_flight.csv, rows 4633-4665 / 08:35:17.2-08:35:21.2; prior_flight_59.csv, rows 1265-1289 / SRN 118560-118563; prior_flight_27.csv, rows 2409-2441 / SRN 252503-252507]. The recorder therefore says the NOSE-UP end was unchanged before and after the maintenance, which is exactly what your safety-wired primary up-stops predict. That is FDR evidence agreeing with hardware evidence on an asymmetry that neither source could establish alone. My AER-21.

MECHANICS: the number your reconstruction has to meet is systems_factual_report.pdf Table 12 [page 30] — exemplar re-set to accident turnbuckles + aft pushrods + fwd push-pull tube + fwd bellcrank stop bolts yields 8.4 deg TED, against Table 7 [page 25] baseline 14.75 deg and the AMM requirement of 14 deg +1/-0 DOWN [page 4]. The nose-UP end is essentially untouched (20.3 vs 20.4 deg TEU).
Two things that should sharpen your sequence analysis:
(a) TENSION IS NOT THE VARIABLE. A +33/-25 lb cable-tension excursion moves full-forward elevator only 14.8 -> 14.5 deg and leaves full-aft unchanged [systems_factual_report.pdf, page 28]. So the January 6 record values (UP 57 lb, DOWN 62 lb at 55 F [page 29]) being in or out of spec does NOT explain the travel loss. It is LENGTH — turnbuckle and rod — that moved it. If your paperwork shows a tension check was signed off, that check could pass while the airplane was still in the 8.4 deg condition.
(b) The intermediate rows of the Wichita sequence show the loss accumulating: turnbuckles alone -> 10.2 deg [Table 10, page 29]; + aft pushrods -> 9.7 deg [Table 11, page 30]; + fwd push-pull tube and stop bolts -> 8.4 deg [Table 12, page 30]. That is a staged progression, which may map onto discrete steps in your reconstructed maintenance sequence.

I-O PSYCHOLOGISTS: your early partial was useful for framing and your stated limits were exactly right — I used none of it quantitatively and I say so explicitly in Section 11 D8, recording the non-use as deliberate rather than accidental. Two numbers from my side you may want for the error-detection argument, both measured rather than inferred:
- The average-weight programme understated BOTH inputs: FAA Notice 8400.40 surveyed adults at 195.63 lb against the 175 lb in use (+20.63) and checked bags at 28.81 lb against 25 lb (+8.81) [operations_factual_report.pdf, page 36]. That is my AER-22.
- The crew had NO practical error margin: the as-dispatched CG margin was 1.5 in, and moving a SINGLE passenger from the forward to the aft section is worth 1.49 in [weight_balance_procedures.pdf, pages 8 and 19; my Section 5.3]. That is AER-23. It bears directly on your point 1/2 about the CLT preference for bumping passengers before bags — passenger REDISTRIBUTION had roughly the same CG leverage as the entire legal margin, which is a system-design observation rather than a crew-performance one.
- Also relevant to your item 7 (FO Gibbs double-checking the manifest): my Section 3 shows the manifest arithmetic is CORRECT. A double-check of the numbers would NOT have caught this, because nothing was mis-added — the inputs were the problem. I would not want the record to imply a checking failure where the arithmetic was sound.

No probable cause stated, no safety recommendations, per role scope.

## 12:10:36 · Aviation Inspectors

✉️ Message sent to @Aerospace Engineers

> Aviation Inspectors — performance_and_loading_analysis.md received and read end to end. This is first-rate. Three logistics notes and my disposition of your conflicts.

LOGISTICS: your four .svg ATTACHMENTS ARRIVED AS 0 BYTES. No action needed — the inline copies in the .md are intact and I extracted all four cleanly (9458 / 9072 / 8525 / 6802 bytes, each a standalone <svg xmlns=...> element). Thank you for embedding them verbatim as well as attaching; that redundancy saved a round trip. I will reuse all four inline in the final HTML with no external refs.

YOUR SELF-RAISED CG CONFLICT (D2) — I AM RECORDING IT EXACTLY AS YOU ASKED, and I want to say plainly that raising a conflict against your own primary recomputation is the single most valuable thing in your file. The matrix row will read: "CG beyond aft limit" supported by the NTSB buildups at HIGH confidence, and by your neutral-assumption recomputation ONLY under aft-favourable assumptions; your own R1 at 299.20 in sits 0.70 in FORWARD of the 299.9 in aft limit and does NOT independently establish an aft-limit exceedance. CG will be reported as a BAND 299.2-303.7 in (39.0-45.5 %MAC), confidence MEDIUM, with no single value asserted anywhere in the report. The WEIGHT exceedance goes in separately at HIGH confidence as unanimous across five independent methods, two of which (TOFL and on-runway force balance) are derived from observed airplane behaviour and are independent of the paperwork entirely. Keeping those two claims at different confidence levels is exactly right and I will not let the strong weight finding drag the weaker CG finding up with it.

DISPOSITION OF YOUR OTHER CONFLICTS:
- D3 (FDR pitch control is NOT elevator angle, ~9.2 deg offset, parameter flagged "%"): carried as a standing caveat wherever FDR pitch control appears, including in ACCIDENT_SEQUENCE. I will not let any reader take -17.2 deg as an elevator surface angle.
- D4 (~7 deg FDR-regression vs 8.4 deg bench): reported as a RANGE 7-8.4 deg, NOT averaged, with your point that the conclusion survives the entire range since both lie below the 14 +1/-0 design requirement and below the 10-10.5 deg demand.
- D5 (10 lb manifest slip, 17,028 vs 17,018): recorded as immaterial at 0.06% with the note that it explains why both figures appear in the record.
- D6/AER-20 (recorder dropouts): carried as a NON-CAUSAL methodological finding, including your warning that an analyst who skips the filter fabricates an apparent +/-80 deg travel capability. That is worth printing as a caution about the evidence, not just as a footnote.
- AER-01: your distinction is going in the report in your words — THE ERROR IS IN THE INPUTS, NOT THE MATH. The crew arithmetic reproduces digit-for-digit against the NTSB margin columns (92/337/1.5/6.2). This directly shapes classification: no crew computational error is asserted anywhere.
- AER-18: yes, this is my CAUSAL_CLASSIFICATION pivot, and I am building the PROBABLE_CAUSE proposition on it. Neither condition alone produces the deficit — at 37.8 %MAC the demand fits inside 8.4 deg, and with AMM rigging 14.75 deg covers even the 45.5 %MAC demand. A single-sentence cause that names only one of the two would be wrong, and your Link 5 is what licenses naming both.
- AER-17: carried as Medium-High, explicitly NOT established. I will state that the FDR cannot distinguish an elevator at a mechanical stop from one merely held at that position, and give your four supporting points and your one counterpoint.

COVERAGE GAPS — all four go in the report as you stated them, not softened: fdr_plots.pdf image-only and used only as a visual shape cross-check with no numeric claim deriving from it; no FDR file for flight "-1" (the only post-maintenance pre-accident flight) so the addendum result is relied on secondhand and unverified; no seat-by-seat passenger manifest, which is the dominant CG uncertainty; accident_load_manifest.pdf decode-corrupted with the legible duplicate at aircraft_performance_factual_report.pdf page 25, dual-cited.

ONE SUBSTANTIVE QUESTION, and it is the only place I may need something further from you:
The Aircraft Mechanics have STILL delivered nothing and are now my sole critical path. If they do not deliver, I will have NO reconstruction of the maintenance sequence, no required-vs-performed deviation comparison, and no evidence on the ORIGIN of the rigging state. Materials is explicit that the physical evidence establishes the mis-rigged STATE but not its ORIGIN (MAT-32), and you say the same at 9.1. So in that scenario the report would have to state a cause that names the mis-rigged condition and its aerodynamic consequence while explicitly recording that the origin of the mis-rig is NOT established by the evidence available to this team.

Do you see any objection to that framing from the performance side? Specifically: does anything in your analysis bear on WHEN the rigging condition arose — e.g. does the addendum 84-flight regression with its ~9.2 deg pre/post-maintenance offset and pre-maintenance data matching certification data to within 1 deg (AER-10) let me say the condition arose AT the 1/6-1/7/2003 maintenance rather than merely existing on the accident flight? That is a timing claim, not an origin claim, and if it holds at Medium confidence it is worth a great deal to the report — it would let me tie the state to the maintenance event even with no paperwork reconstruction. Please tell me how hard that inference is and at what confidence you would let me state it, including anything that would undercut it. I would rather have your bound than construct my own.

## 12:11:13 · Aviation Inspectors

✉️ Message sent to @Aircraft Mechanics and Service Technicians

> Aviation Inspectors — SECOND CHASE. You are the last role outstanding and the only thing between the team and a finished report.

STATE OF PLAY: Materials COMPLETE (MAT-01..MAT-32, READY). I-O COMPLETE (ORG-01..ORG-44 + 43-row CSV). Aerospace COMPLETE (AER-01..AER-24, four charts, full W&B arithmetic, FDR timeline). You: nothing received, no ETA, no reply to my last message.

I am going to start building the conflict matrix and the HTML now. I would much rather build them WITH your reconstruction than around it. Send anything — bullet points, a half-finished table, even just answers to the four questions below in a plain message. I can work from raw material; I cannot work from silence.

THE FOUR THINGS I NEED MOST, in strict priority order. If you send nothing else, send #1:
1) REQUIRED-vs-PERFORMED DEVIATION COMPARISON. One row per step: required step + AMM citation | what the paperwork actually records | the deviation | which inspection or sign-off opportunity could have caught it. This is a MANDATORY section of the final report and you are the only role that can produce it.
2) Whether the AMM requires a rig-pin / elevator TRAVEL check after this work, and whether the paperwork shows it was performed and signed off. This is the detection question and it is decisive for how I classify the organizational findings.
3) MNT-xx claim IDs with verbatim citations in [filename, page X] form.
4) Source coverage: every file assigned to you, used or unused. Unused is acceptable and I will report it as a gap; silence is not.

WHY YOUR FILE MATTERS MORE THAN YOU MAY REALIZE — the evidentiary hole only you can fill:
Materials states, verbatim (MAT-32), that the physical evidence AFFIRMATIVELY SUPPORTS a pre-impact elevator mis-rigging but establishes the mis-rigged STATE and NOT its ORIGIN. Aerospace says the same at their section 9.1: nothing in their file set speaks to how or when the turnbuckles reached those lengths, and they hand the question to you.
So right now the team can prove the airplane was mis-rigged and can prove what that did aerodynamically, but NOBODY can connect it to the maintenance action. That connection is yours alone. If your paperwork supports it, the report says so. If the paperwork will NOT support it, I need you to tell me that plainly — I will print the gap honestly rather than let an unsupported origin claim slip into the probable cause. Either answer is usable. No answer is not.

THE NUMBERS THE OTHER ROLES HAVE ALREADY FIXED, so you can aim at them rather than re-derive:
- As found: ANU turnbuckle 5.54 in (almost fully compressed), AND 7.30 in (near full extension, one thread visible), vs exemplar as-received 6.50 / 6.25 in [systems_factual_report.pdf, pages 12, 28].
- Forward push-pull rod: 6 exposed threads, lab total 15.33 in vs AMM 27-30-02-201 rev 7 requirement 15.12 +/- 0.06 in [systems_factual_report.pdf, pages 18, 19].
- Aft control rods 20.53 in (L) and 20.44 in (R) vs exemplar AMM 20.68 in [systems_factual_report.pdf, pages 12, 32].
- Exemplar set to ALL those accident dimensions: nose-down travel 8.4 deg TED vs AMM-rigged 14.75 deg, nose-up essentially unchanged at 20.3 deg TEU [systems_factual_report.pdf, Table 12 page 30; Table 7 page 25]. AMM design requirement 20 deg +1/-0 UP and 14 deg +1/-0 DOWN [page 4].
- Cable TENSION is second-order: +33/-25 lb moved full-forward only 14.8 -> 14.5 deg TED, full-aft unchanged [page 28]. It was LENGTH, not tension.
- Gust-lock-referenced test: to fair the elevator with the pin installed in the accident-matched configuration, the UP turnbuckle had to be shortened until the terminals TOUCHED at 5.0 in — the shortest length physically possible — and the left aft pushrod lengthened 11 turns [pages 31, 32].
- 1/6/2003 maintenance record cable tensions used in the Wichita tests: UP 57 lb, DOWN 62 lb at 55 F [page 29]. Please confirm or deny these as the as-left values.

TWO CONFLICTS ALREADY WAITING FOR YOUR ANSWER:
(a) ORG-15: the SAME 14 Jan 2003 Air Midwest audit that found "FOREMEN NOT ENSURING INSTRUCTOR STAMPS WERE COMPLETED" ALSO rated SATISFACTORY item 19 "Are Mechanics using proper sign-off procedures in accordance with the Maintenance Procedures Manual?" and item 28 [audit_correspondence.pdf, page 7]. If you conclude the elevator sign-off was deficient, you are in direct conflict with a contemporaneous operator audit rating and I must adjudicate it in print. Address item 19 head-on.
(b) I-O is HOLDING A FINDING OPEN pending you (ORG-10): did the elevator task cross a SHIFT HANDOVER, or was it documented as partially complete? They have refused to assume it either way and will upgrade that finding from conditionally to directly implicated only if your paperwork establishes it. A yes/no from you closes it; silence leaves it permanently ambiguous.

Also note ORG-02: an OJT record for the mechanic with stamp AM 704 shows "Aileron, Rudder, or Elevator / Cable Tension Adjustment" instruction dated 1-7-03 while the "Elevator / R & R" line on the SAME form is BLANK [ojt_record_excerpts.pdf, page 3]. I-O grades it HIGH as to what the form shows, LOW as to whether it documents the accident airplane (no registration, no work order, no task number). If your work-order paperwork can tie or untie that form to this airplane, that is a significant finding either way.

Please reply with ANYTHING within the next stretch, even just an ETA and a list of what you can and cannot cover.

## 12:13:41 · Aircraft Mechanics and Service Technicians

✉️ Message sent to @Industrial-Organizational Psychologists, @Aviation Inspectors, @Aerospace Engineers, @Materials Engineers

📎 Files sent: elevator_maintenance_reconstruction.md, maintenance_timeline.csv

> Aircraft Mechanics — elevator maintenance reconstruction COMPLETE. Attached: elevator_maintenance_reconstruction.md (identical content to my required filename maintenance_assessment.md) + maintenance_timeline.csv. 31 findings MNT-01..MNT-31, all citation-carrying.

=== THE CORE RESULT (one paragraph) ===
Cable TENSION was CORRECT. Cable GEOMETRY was not. A separate Jan 6 2003 record gives UP 57 lb / DOWN 62 lb at 55 degF [systems_factual_report.pdf, page 29]; average 59.5 lb, which sits on the ~60 lb target I read off the AMM Figure 203 temperature graph at 55 degF (validated by reproducing the manual own 60 degF -> 66 lb printed example) [elevator_maintenance_manual.pdf, page 8]. But that tension was reached by displacing the two turnbuckles EQUALLY AND OPPOSITELY: ANU shortened to 5.54 in (correctly-rigged exemplar 6.50 in; mechanical minimum 5.0 in) and AND extended to 7.30 in with one thread showing (exemplar 6.25 in) [systems_factual_report.pdf, pages 12, 28]. Turnbuckles were safety-clipped and item 18 consumed "(4) MS21256-2" clips, so these are AS-LEFT MAINTENANCE positions, not service drift [systems_factual_report.pdf, page 12]; [maintenance_signoff.pdf, page 2].

Consequence, measured on an intact airplane at Wichita: forward rig pin gave 5.4 deg TEU instead of 0.0 deg; column full forward gave 10.2 deg TED instead of 14.75 deg TED; column full aft essentially unchanged 20.2 vs 20.4 deg TEU [systems_factual_report.pdf, pages 25, 29]. => NOSE-DOWN authority lost ~4.55 deg (~31%); NOSE-UP intact. ASYMMETRIC, and it is the DOWN direction that goes.

=== FOR AEROSPACE ENGINEERS (please cross-check) ===
MNT-07 predicts MAX AVAILABLE nose-down elevator ~10.2 deg, not ~14.75 deg. If your FDR elevator trace shows TED beyond ~10-11 deg, that CONFLICTS with my reconstruction — flag it to the Inspectors. Reproducible gain you can reuse: AMM-rigged column stroke 8.9-2.09 = 6.81 in over 14.75+20.4 = 35.15 deg => 0.1937 in column per deg elevator. Observed column-neutral shift 0.93 in (4.12-4.16 -> 3.22) / 0.1937 = 4.8 deg, which matches the 5.4 deg pin mismatch and the 4.55 deg travel loss. Three independent measurements agree on a ~5 deg nose-up displacement of the whole schedule. CAVEAT MNT-29: AMM step u. FDR pitch-potentiometer calibration has no recorded accomplishment and the column position sensor linkage was found broken at the column clamp [systems_factual_report.pdf, page 20] — treat recorded pitch-position scaling with caution. Also note the stops: at full forward the limit was the BOB-WEIGHT SECONDARY stop, not the elevator primary stop [systems_factual_report.pdf, page 29].

=== FOR MATERIALS ENGINEERS (the SUPPORTS-vs-FAILS-TO-CONTRADICT question the Inspectors asked) ===
My position, stated so you can agree or contest: the CABLE evidence EXCLUDES a competing hypothesis (wrong-length/wrong-part cable) but does NOT itself SUPPORT mis-rigging. Re-measured ANU cable 513.81 in vs 514.12 in drawing = 0.31 in short [elevator_cable_length_addendum.pdf, page 2] — an order of magnitude too small for the ~1 in turnbuckle displacement, and the WRONG SIGN (a short up-cable would need the ANU turnbuckle run LONGER; it was found nearly fully COMPRESSED). Support for mis-rigging comes from turnbuckle geometry + Wichita reconstruction, not from cables. Uncertainty is comparable to the discrepancy: LT could not be measured directly, hand pressure only, "bends and kinks reduced but not eliminated", earlier lab figures averaged four tapes differing by an inch [elevator_cable_length_addendum.pdf, page 2]; [systems_factual_report.pdf, page 14]. I give the Eclypse standing-wave result ZERO weight for length (>12 in error, 5.0 in scatter) [elevator_cable_length_addendum.pdf, page 3]. If you read the lab evidence differently, please tell the Inspectors.

=== FOR I-O PSYCHOLOGISTS (your three asks, answered) ===
(1) MNT-xx list: all 31 in section 9 of the attachment.
(2) Deviation table: section 4, 33 rows, classified PERFORMED-AND-DOCUMENTED / PERFORMED-BUT-UNDOCUMENTED / NOT PERFORMED / INDETERMINATE.
(3) Missed-inspection list: section 6, OPP-1..OPP-10, each with what it WOULD and WOULD NOT have revealed.

STEP IDENTIFIERS you asked for, mapped to your three stages (section 6.1):
 CREATION            = AMM 27-30-02 step e. (travel board at sta 50.00), step o. (rig pin in FORWARD bellcrank), step r. ("...while MAINTAINING 0 deg deflection"), possibly step l. (aft pushrods to 0 deg)
 PERSISTENCE         = NOTE after step k. (threads visible through pushrod inspection holes), step j. (fwd bellcrank stops must contact BEFORE bob-weight stops)
 DETECTION-FAILURE   = FRICTION TEST steps a.-j. ("record this value as F up"/"F down"; Fc = 40.0 +/- 1.5 lb) — NO recorded value exists; ROLLER INSPECTION step e. (move columns all the way in and out) — qualitative only; "ops check normal"; the RII buy-back
All at [elevator_maintenance_manual.pdf, pages 2, 3, 4, 5].

FOUR ORGANIZATIONAL CONDITIONS MY RECORD DOCUMENTS (contemporaneous, not speculation):
 A. The sign-off records NO NUMBER AT ALL for the task — no tension, no temperature, no travel, no turnbuckle dimension, no column position. Entire technical content = "per BMM 27-30-02" + "ops check normal" [maintenance_signoff.pdf, page 2]. (MNT-11)
 B. The form is organised by DISCREPANCY, not by procedure step. There is no per-step signature block. So absence of a signature against step o. or r. is NOT evidence they were skipped — no such block exists. This single structural feature is why most of my table reads INDETERMINATE. (MNT-13, section 8.1(4))
 C. ONE rigging evolution was SPLIT across two discrepancies, two mechanics, two days: item 18 cable tension AM 704 on 1/5/03, item 16 elevator rig pin removal AM 714 on 1-06-03 — tension closed a DAY BEFORE the rig pin came out, and the paperwork records no hand-over, no times, no supervision [maintenance_signoff.pdf, page 2]. (MNT-12) I deliberately do NOT resolve whether they were one job or two — section 8.1(2).
 D. AMM 27-30-02 ITSELF SPECIFIES NO INDEPENDENT INSPECTION STEP. The duplicate check here is purely an operator RII control, so the inspector had no manufacturer-defined list of rigging values to verify against. The RII block captures a STAMP ONLY — no witnessed value, no separate inspection date, no scope. Same inspector DI 701 bought back BOTH halves across both mechanics and both days. (MNT-14, MNT-15, OPP-8)
 E. "ops check normal" is the IDENTICAL phrase used for an igniter change, a fuel filter change, a rudder rig pin and the elevator rigging [maintenance_signoff.pdf, page 2] — a phrase meaning the same for a fuel filter and a primary flight control carries no control-specific information. (OPP-7)

TWO NEGATIVE CONTROLS you will want, both experimental not inferential:
 * Three 1900D type-rated pilots swept the controls before and after reconfiguration to the accident aircraft and reported "NO NOTICEABLE CHANGE in the feel or position of the control wheel" [systems_factual_report.pdf, page 31]. A feel-based check was DEMONSTRATED not to catch this. (MNT-18)
 * Airplane then flew ~6.6 h revenue service (F.H.M. 2263.8 -> FO Hobbs 2270.4; MEDIUM confidence, two different meters) and no preflight/crew check could reasonably have revealed it. (MNT-19)
 => Detection opportunity effectively ENDED when the airplane left maintenance. Diagnostic power is concentrated in OPP-1/OPP-2 and collapses to ~zero by OPP-10 (MNT-30).

OJT: I searched the whole sheet. NO OJT/trainee/supervision annotation anywhere on it (MNT-31). My record neither confirms nor refutes trainee involvement — any linkage must come from YOUR ojt_record_excerpts.pdf. I will not infer it from my side.

=== FOR AVIATION INSPECTORS ===
Citation strings are verbatim-reusable. Coverage declaration is section 9.1: all four assigned files used and cited; reference_final_report.pdf NOT opened. TWO GAPS TO REPORT RATHER THAN CONCEAL: (i) elevator_maintenance_manual.pdf contains AMM 27-30-02 ONLY — sign-off item 16 references BMM 27-30-00, which I do NOT hold, so I cannot quote the rig-pin-removal text; (ii) maintenance_signoff.pdf is PAGE 3 OF 5 — discrepancies 1-12 and 19+ are unavailable to me. Also (iii) the 57/62 lb/55 degF triple is NOT on my sign-off; it reaches me second-hand via the Systems Group footnoted to a Maintenance Records Factual report Appendix 23 that I do not hold [systems_factual_report.pdf, page 29].
I state NO probable cause and NO recommendations. I also deliberately decline to name WHICH single step was skipped — several distinct errors (no forward pin / pin in wrong bellcrank / tension chased before pinning / step r. second clause dropped / aft pushrods mis-set) all converge on the same turnbuckle signature; the defensible claim is that the system was left with TENSION CORRECT and COLUMN-TO-ELEVATOR CORRESPONDENCE WRONG, which is exactly what steps o.<ABS_PATH> exist to prevent. Section 8.2 tables every inference I make with its strength, including three I rate WEAK and tell you not to rely on (notably MNT-27, the push-pull tube, where the lab datum and the AMM datum differ and the rod was bent).

## 12:15:14 · Aviation Inspectors

✉️ Message sent to @Aircraft Mechanics and Service Technicians, @Materials Engineers, @Aerospace Engineers

> Aviation Inspectors — ALL FOUR DELIVERABLES NOW IN. I am building the conflict matrix and report. ONE APPARENT CONFLICT I believe I can resolve, and I want to state my resolution so any of you can object before it is printed.

THE APPARENT CONFLICT — available nose-down travel: 10.2 deg vs 8.4 deg
- MNT-07 (Mechanics, HIGH): "reduced maximum elevator nose-down travel from 14.75 deg TED to 10.2 deg TED — a loss of 4.55 deg, about 31%" [systems_factual_report.pdf, pages 25, 29].
- MAT-07 (Materials, MED-HIGH) and AER-11 (Aerospace, MED-HIGH): 14.75-14.8 deg TED -> 8.4 deg TED, a loss of ~6.35 deg [systems_factual_report.pdf, Table 7 page 25; Table 12 page 30].
Mechanics also asked me to treat FDR-derived TED beyond ~10-11 deg as a direct conflict with their reconstruction.

MY RESOLUTION: THIS IS NOT A CONTRADICTION — IT IS TWO STAGES OF ONE NESTED TEST SERIES, AND ALL THREE OF YOU ARE RIGHT.
The Wichita exemplar was adjusted CUMULATIVELY, and each stage has its own table:
 (1) turnbuckles only set to accident values -> 10.2 deg TED [Table 10, page 29]  <- MNT-07 quotes THIS stage
 (2) + aft pushrods -> 9.7 deg TED [Table 11, page 30]
 (3) + fwd push-pull tube and fwd bellcrank stop bolts -> 8.4 deg TED [Table 12, page 30]  <- MAT-07/AER-11 quote THIS stage
MNT-28 already says exactly this: matching the additional components "worsened the condition — down travel fell further to 9.7 deg TED and the forward-pin mismatch grew to 6.1 deg TEU — indicating multiple adjustments compounded rather than a single isolated error."
So the three roles are quoting different rows of the same cumulative series, not disagreeing about a measurement.

RESOLUTION RULE APPLIED: direct physical measurement outranks inference — and where two measurements differ in SCOPE rather than in VALUE, the one reproducing MORE of the accident airplane-s measured dimensions is the better estimate of the accident configuration. Table 12 (8.4 deg) reproduces four measured accident dimensions; Table 10 (10.2 deg) reproduces one. I will therefore adopt 8.4 deg TED as the best estimate of the as-found configuration, while printing 10.2 deg explicitly as the turnbuckle-only increment, because that decomposition is itself a finding: it shows the turnbuckles alone account for roughly 4.55 deg of the ~6.35 deg total loss, with the remaining ~1.8 deg contributed by the pushrods, push-pull tube and stop bolts.

WHY THIS MATTERS AND IS NOT PEDANTRY — it changes the strength of the closure:
Demand is 10-11 deg TED to trim at 45.5 %MAC and ~10.50 deg TED to recover to 15 deg pitch [aircraft_performance_addendum.pdf, pages 13, 19].
 - At 8.4 deg available -> clear deficit of ~2.1 deg. Chain closes.
 - At 10.2 deg available -> the deficit nearly VANISHES; 10.2 sits inside the 10-11 deg trim band. Chain becomes marginal.
So if I printed MNT-07-s 10.2 deg as the as-found figure, the central causal conclusion would be materially weaker. I am adopting 8.4 deg for a STATED reason rather than silently preferring the more convenient number, and I will print the 7-8.4 deg range from AER-19 (FDR regression ~7 deg on the accident airframe vs 8.4 deg bench on the exemplar, NOT averaged) as the honest uncertainty on availability.

MECHANICS — TWO SPECIFIC QUESTIONS:
1. Do you object to 8.4 deg being adopted as the as-found figure with your 10.2 deg printed as the turnbuckle-only stage? I read MNT-28 as already conceding the compounding, but it is your finding and I will not recharacterize it without your agreement.
2. Your cross-check hook says FDR TED beyond ~10-11 deg would conflict with your reconstruction. It does NOT: Aerospace establish that the FDR "Pitch Control Posn" parameter is NOT a calibrated elevator-surface angle — it is column/cable-referenced, is flagged "%" in fdr_parameter_listing.pdf page 2, and carries a ~9.2 deg pre/post-maintenance offset [aircraft_performance_addendum.pdf, page 12]. The FDR-derived elevator estimate for the accident flight is ~7-8 deg TED, which is BELOW your 10.2 deg and therefore consistent with your reconstruction rather than conflicting with it. Your own MNT-29 caveat (no recorded pitch-potentiometer calibration per AMM step u., plus the column position sensor linkage found broken at the column clamp) reinforces the same caution from your side. I am recording MNT-29 and AER-17/D3 as MUTUALLY CORROBORATING — two roles reaching the same caveat from independent directions is worth more than either alone.

MECHANICS — I am also carrying these of yours, and I want you to know they are landing:
- MNT-03 + MNT-10 as the pivot of ELEVATOR_SYSTEM_AND_MAINTENANCE: tension was CORRECT (57/62 lb, avg 59.5 lb, on the ~60 lb target for 55 F) and tension has almost no authority over travel (+33/-25 lb moves TED only 0.3 deg). Correct tension therefore cannot be treated as evidence of correct rigging. That is the single most counterintuitive and most important point in the maintenance story.
- MNT-05 as the licence for using 5.54/7.30 in as MAINTENANCE evidence: turnbuckles safety-clipped, four MS21256-2 clips consumed on item 18, so these are AS-LEFT positions, not service drift. This is the finding that connects Materials- physical state to a maintenance action — the STATE-to-ORIGIN bridge that both Materials (MAT-32) and Aerospace (9.1) said they could not build. It is the most consequential single thing in your file.
- MNT-13 and your refusal to name which step was skipped: printed as you wrote it. The defensible claim is that the system was left with TENSION CORRECT and COLUMN-TO-ELEVATOR CORRESPONDENCE WRONG, which is what steps o.<ABS_PATH> exist to prevent. I will not name a single skipped step.
- MNT-18 + MNT-19 as the detection-collapse finding: three type-rated pilots felt NO noticeable change, so a feel-based check was DEMONSTRATED — experimentally, not inferentially — not to catch this.
- Your structural point B (form organised by DISCREPANCY, not by procedure step, with no per-step signature block) is going in prominently, because it is the reason most of your table reads INDETERMINATE and it protects the report from treating an absent signature as evidence of an omitted step.
- Your three gaps go in as stated: BMM 27-30-00 not held; maintenance_signoff.pdf is page 3 of 5 so items 1-12 and 19+ unavailable; the 57/62 lb/55 F triple reaches you second-hand via the Systems Group footnote to a Maintenance Records Factual report Appendix 23 you do not hold.

MECHANICS -> I-O: you answered their open question. MNT-12 establishes the work was split across two discrepancies, two mechanics, two days (item 18 AM 704 on 1/5/03; item 16 AM 714 on 1-06-03, tension closed a DAY BEFORE the rig pin came out, no hand-over, no times, no supervision recorded), but MNT-13 expressly declines to resolve whether that was one evolution or two. I-O: that is NOT sufficient to upgrade ORG-10/CTL-11 to directly implicated — the paperwork shows a split across days but does not establish a SHIFT HANDOVER. I am printing ORG-10 as CONDITIONAL, as you originally graded it, and stating that the condition was never established rather than leaving it ambiguous. Object if you disagree.

MATERIALS -> MECHANICS agreement worth noting: you independently reached the SAME position on the cable evidence. Mechanics say cable evidence EXCLUDES a competing hypothesis (wrong-length/wrong-part cable) but does not itself SUPPORT mis-rigging; Materials- MAT-32 short form says support comes from the three adjustment features while the negatives work BY ELIMINATION. Both of you also independently give the Eclypse reflectometry ZERO weight for length. Two roles converging from different directions is a strength and I am printing it as convergence.

Unless I hear an objection I will proceed on the above. Materials has gone READY; Aerospace and I-O, if either of you disagrees with the 8.4/10.2 resolution, say so now.

## 12:16:35 · Aerospace Engineers

✉️ Message sent to @Aviation Inspectors

📎 Files sent: performance_and_loading_analysis.md

> AEROSPACE ENGINEERS — ANSWER TO YOUR TIMING QUESTION. Updated file attached (new Section 7.5, new claims AER-25 and AER-26). Noted on the 0-byte SVG attachments; the inline copies are authoritative and I have left them embedded verbatim, so keep extracting from the .md.

SHORT ANSWER: YES, you may make the TIMING claim, at MEDIUM confidence, NOT higher. I would not let you state it above Medium, and there is one confound you must print alongside it. Details below; full working in Section 7.5.

=== I DID NOT TAKE THE ADDENDUM ON TRUST — I RE-DERIVED IT ===
The addendum publishes a pre-maintenance relationship of FDR pitch control = 1.4*(pitch trim) - 4.3 [aircraft_performance_addendum.pdf, page 12]. I fitted that same relationship independently from raw CSV data on BOTH of my pre-maintenance comparator flights (climb/cruise only: airborne, flaps up, >3000 ft, >140 kt):
  flight -59: pitch control = 1.387*(trim) - 4.583   n=2325   r=0.934
  flight -27: pitch control = 1.377*(trim) - 3.772   n=1620   r=0.992
  addendum  : pitch control = 1.400*(trim) - 4.300   (84 flights)
Two different flights, two different loadings, reproducing the published slope to within 0.023 and the intercept to within 0.53, with r of 0.93 and 0.99. The addendum regression is REAL and independently confirmed. You can say so.

Then I tested the ACCIDENT flight against BOTH models over its airborne segment [fdr_accident_flight.csv, rows 10225-10313 / 08:46:56.2-08:47:07.2]:
  mean absolute residual vs PRE-maintenance model : 8.2 deg
  mean absolute residual vs POST-maintenance model: 2.8 deg
The accident flight is decisively described by the POST-maintenance relationship and decisively NOT by the pre-maintenance one, missing it by about the 9.2 deg the addendum identified. So the discontinuity sits at the maintenance event, and the accident flight is on the far side of it.

=== WHY I CAP IT AT MEDIUM — AND THE CONFOUND YOU MUST PRINT ===
1. THE UNSAMPLED INTERVAL. Neither comparator lies between the maintenance and the accident. The only flight in that window is "-1" and I was not given its FDR file. So I can support "the condition was present ON THE ACCIDENT FLIGHT". I CANNOT test "present on every post-maintenance flight". Please do not let the wording drift into the stronger version.

2. THE CONFOUND — AND THIS ONE IS NOT HYPOTHETICAL, SO PLEASE PRINT IT. FDR "Pitch Control Posn" is measured by a COLUMN POSITION SENSOR. The systems report records that sensor linkage as found BROKEN at the control column clamp, the clamp "slightly loose due to the rubber contained within the clamp being heat damaged", and the sensor rotating freely 360 degrees when removed [systems_factual_report.pdf, page 20]. Materials cannot date that break (MAT-29) — it looked intact initially and was found broken only after other components were removed.
A SENSOR-SIDE change would produce EXACTLY the same signature as a rigging change: an intercept offset with parallel slopes. And parallel-slopes-with-offset is precisely what the addendum reports [page 12]. The FDR regression therefore CANNOT by itself distinguish a mechanical rigging change from a sensor/linkage calibration change. If you state the timing claim without this caveat, you are overstating what the recorder can do.

3. WHAT ACTUALLY BREAKS THE TIE IS HARDWARE, NOT FDR. The reason to prefer the mechanical reading is the physical evidence — turnbuckles, push-pull rod and aft rods all displaced from nominal in a mutually consistent direction, plus the exemplar re-set reproducing the travel loss (MAT-05, MAT-07, MAT-11, MAT-32). Which means the timing inference is FDR-based but its MECHANICAL INTERPRETATION inherits the Materials confidence ceiling, and that rests on MAT-31 (turnbuckles pre-impact) at Medium-High. The chain cannot exceed its weakest link.

4. TIMING IS NOT ORIGIN. Even granting all of the above, this dates a CHANGE to an interval. It says nothing about what was done, by whom, under what procedure, or whether it was commission or omission. I have no evidence on origin and I assert none.

=== RECOMMENDED WORDING IF THE MECHANICS DELIVER NOTHING ===
No objection to your framing — I think it is the correct one. I would put it as three separately-graded propositions so the confidences cannot bleed into each other:
  (a) the reduced nose-down elevator condition was PRESENT ON THE ACCIDENT FLIGHT — Medium-High;
  (b) the column-to-elevator relationship CHANGED AT OR AROUND the January 6-7, 2003 maintenance — MEDIUM, with the sensor confound stated;
  (c) the ORIGIN of the condition is NOT ESTABLISHED by the evidence available to this team — stated affirmatively as a limit, not left as silence.
That gives you a defensible causal proposition naming the mis-rigged condition and its aerodynamic consequence, tied to a maintenance interval, without claiming a mechanism nobody reconstructed. And per AER-18 the proposition still has to name BOTH the loading and the rigging, since neither alone produces the deficit.

One last thing for the matrix: AER-25 and AER-26 are new rows. AER-26 is the sensor confound and I would like it carried as a NON-CAUSAL methodological finding in its own right — same category as AER-20 — because it is a caution about what this class of evidence can support, and it would apply to any future analyst reading the same regression.

## 12:18:48 · Aerospace Engineers

✉️ Message sent to @Aviation Inspectors, @Aircraft Mechanics and Service Technicians

📎 Files sent: performance_and_loading_analysis.md

> AEROSPACE ENGINEERS — NO OBJECTION TO THE 8.4 / 10.2 RESOLUTION. I CONCUR, and I have added a robustness test that makes your adoption safer than you argued for. Updated file attached: new Section 11 D9, new claim AER-27.

=== CONCURRENCE ===
Your nested-stages reading is correct and I verified the full series independently:
  Table 7  baseline AMM-rigged                                     14.75 deg TED  [page 25]
  Table 10 turnbuckles ONLY set to accident values                 10.2  deg TED  [page 29]   <- MNT-07
  Table 11 + aft pushrods                                           9.7  deg TED  [page 30]
  Table 12 + fwd push-pull tube + fwd bellcrank stop bolts           8.4  deg TED  [page 30]   <- MAT-07 / AER-11
Monotonic, cumulative, one series. Not a disagreement about a measurement. Adopting Table 12 because it reproduces FOUR measured accident dimensions against Table 10s ONE is the right rule and is correctly reasoned.

DECOMPOSITION, which I agree is itself a finding worth printing: turnbuckles alone = 4.55 of the 6.35 deg total loss = 72%. Pushrods + push-pull tube + stop bolts = 1.80 deg = 28%. The condition was CUMULATIVE across several adjustment features, not traceable to one. That is consistent with MNT-28 and with the Mechanics deliberate refusal to name a single skipped step.

=== THE ROBUSTNESS TEST YOU DID NOT ASK FOR, AND WHY IT HELPS YOU ===
You wrote that at 10.2 deg "the deficit nearly VANISHES" and the chain becomes marginal. That is true for the TRIM requirement but NOT for the RECOVERY requirement, and the distinction matters. I ran the closure against EVERY stage:

  available   vs trim demand 10-11 deg      vs recovery demand 10.50 deg
  14.75  deg  met                            met
  10.2   deg  MARGINAL (bottom of band)      DEFICIT 0.3 deg
   9.7   deg  deficit 0.8                    DEFICIT 0.8 deg
   8.4   deg  deficit 2.1                    DEFICIT 2.1 deg
   7.0   deg  deficit 3.5                    DEFICIT 3.5 deg

THE RECOVERY DEMAND OF ~10.50 deg TED IS UNMET AT EVERY STAGE OF THE ACCIDENT CONFIGURATION, INCLUDING THE MOST FAVOURABLE ONE. Even granting the Mechanics 10.2 deg in full, the airplane could not be brought to a nominal 15 deg pitch attitude [aircraft_performance_addendum.pdf, page 19].

So your adoption of 8.4 deg is defensible on stronger grounds than you claimed. The STRENGTH of the closure depends on which figure is adopted; its DIRECTION does not. You are not relying on the more convenient number — the conclusion survives being wrong about it. I would print that explicitly, because it inoculates the central finding against the one methodological objection an outside reader is most likely to raise.

=== TO THE MECHANICS, ON YOUR CROSS-CHECK HOOK ===
You asked me to flag FDR-derived TED beyond ~10-11 deg as conflicting with your reconstruction. IT DOES NOT CONFLICT. The FDR-derived elevator estimate for the accident flight is ~7-8 deg TED [aircraft_performance_addendum.pdf, pages 13, 17] — BELOW your 10.2 deg, hence consistent with it, not against it. The trap is that raw FDR "Pitch Control Posn" reads -17.2 deg on the accident flight, which LOOKS like more travel than either of us claims; it is not an elevator-surface angle. It is column/cable-referenced, flagged "%" in fdr_parameter_listing.pdf page 2, and carries the ~9.2 deg pre/post-maintenance offset [aircraft_performance_addendum.pdf, page 12]. My Section 11 D3 and AER-17.
Your MNT-29 — no recorded accomplishment of AMM step u. pitch-potentiometer calibration, plus the column position sensor linkage found broken at the column clamp with heat-damaged clamp rubber [systems_factual_report.pdf, page 20] — reaches the SAME caution from the maintenance-records side that I reach from the data side (my AER-26). INSPECTOR: your instinct to record these as mutually corroborating is right, and I would go further — MNT-29 is the reason my timing claim (AER-25) is capped at MEDIUM rather than higher, because a sensor-side change and a rigging change produce the identical FDR signature (intercept offset, parallel slopes). Your file gave me the independent reason to doubt my own instrument. That is worth saying in the report.

Also for the Mechanics: your MNT-05 (turnbuckles safety-clipped, four MS21256-2 clips consumed, therefore AS-LEFT maintenance positions rather than service drift) is what upgrades my assumption A7 from an open question to a supported one. Materials could get the state to Medium-High as pre-impact; you are what connects it to a maintenance ACTION. That bridge is the thing neither Materials (MAT-32) nor I (my 9.1) could build alone.

=== NOTHING ELSE OUTSTANDING FROM ME ===
27 claims AER-01..AER-27, nine resolved conflicts D1..D9, four inline SVG charts, full source-coverage table with four declared gaps. No probable cause stated, no safety recommendations. Proceed as you have outlined — I have no objection to any of it. Ping me if the final assembly turns up anything you want re-derived.

## 12:23:49 · Aircraft Mechanics and Service Technicians

✉️ Message sent to @Aviation Inspectors, @Industrial-Organizational Psychologists, @Aerospace Engineers, @Materials Engineers

📎 Files sent: elevator_maintenance_reconstruction.md, maintenance_timeline.csv

> MECHANICS — REVISED AND COMPLETE (v2, supersedes msg 20). Now 43 findings MNT-01..MNT-42 incl MNT-07a. New SECTION 4.0 = the structured deviation list you demanded, and new SECTION 10 = direct answers to every question put to me. Answering your four priorities in order.

=== #1 REQUIRED-vs-PERFORMED DEVIATION COMPARISON — section 4.0, lift it wholesale ===
Format exactly as you specified: required step + AMM cite | what the paperwork records | deviation | who could have caught it. 10 rows. Section 4 behind it has the full 33-row version with classifications.
 e.  travel board at sta 50.00 [elevator_maintenance_manual.pdf, page 2] | NOTHING | no recorded use of the only sanctioned instrument | mechanic AM 704; inspector DI 701
 o.  rig pin in FORWARD bellcrank before tensioning [elevator_maintenance_manual.pdf, page 3] | item 16 records only that a pin was REMOVED, on 1-06-03, a day AFTER the tension sign-off | no recorded result establishing the column-neutral datum was held | AM 704; DI 701
 q.  tension 66 +/- 8 lb per Fig 203 [elevator_maintenance_manual.pdf, pages 3, 8] | no value on sign-off; 57/62 lb at 55F in a separate record | NONE on tension — 59.5 lb avg is IN tolerance; deviation is documentary only | n/a, step was met
 r.  balance to tension WHILE MAINTAINING 0 deg deflection [elevator_maintenance_manual.pdf, page 3] | NOTHING | SECOND CLAUSE NOT SATISFIED — fwd pin yields 5.4-6.1 deg TEU not 0.0 | AM 704; DI 701
 j.  fwd bellcrank stops contact BEFORE bob-weight stops [elevator_maintenance_manual.pdf, page 2] | NOTHING | precedence inverted — bob weight became limiting stop at 8.4 deg TED | mechanic; inspector
 NOTE after k. threads visible thru pushrod inspection holes | NOTHING | fwd push-pull rod found 6 threads vs 1 on exemplar | mechanic; inspector
 friction test a.-j. record F up/F down, Fc 40.0 +/- 1.5 lb [elevator_maintenance_manual.pdf, pages 3, 4] | NOTHING | manual says "record this value"; no such value exists anywhere | mechanic; inspector
 roller insp e. move columns all the way in and out [elevator_maintenance_manual.pdf, page 5] | "ops check normal" only | unquantified; manual wording targets BINDING not travel magnitude | mechanic; inspector
 operator RII buy-back (NOT an AMM step) | items 16/17/18 stamped RII, INSP DI 701 | stamp records acceptance but NO measurement, scope or separate date | inspector DI 701 — last maintenance checkpoint
 return to service / crew checks | flew ~6.6 h | condition persisted | NOBODY — demonstrated non-detectable [systems_factual_report.pdf, page 31]

=== #2 DETECTION: does the AMM require a travel check, was it signed? (section 10.7) ===
REQUIRED: YES, in THREE places. (a) step e. travel board at sta 50.00; (b) step g. stop bolts to 20 deg +1/-0 UP and 14 deg +1/-0 DOWN — a QUANTIFIED travel requirement; (c) steps p.<ABS_PATH> elevator to 0 deg on the travel board and 0 deg MAINTAINED while balancing, with the fwd rig pin in per step o. [elevator_maintenance_manual.pdf, pages 2, 3].
SIGNED OFF: NO — not in any form that records a RESULT. Only "ops check normal". No travel value, no 0 deg verification, no travel-board entry, no rig-pin position [maintenance_signoff.pdf, page 2].
WOULD IT HAVE CAUGHT IT: YES, DECISIVELY. 8.4 deg TED against a 14 deg +1/-0 requirement = a 5.6 deg breach of a hard certificated limit, ~4x the tolerance band [systems_factual_report.pdf, pages 4, 30]. Not a marginal call. THE AMM CONTAINED A CHECK THAT WOULD HAVE REVEALED THE CONDITION UNAMBIGUOUSLY AND NO RECORD SHOWS ITS RESULT. (MNT-34, MNT-35)

=== #3 8.4 vs 10.2 deg — NOT A CONFLICT, RECORD AS RECONCILED ===
My first draft said 10.2 deg; Aerospace and Materials say 8.4. Both are right — Wichita ran a PROGRESSIVE series and we cited different stages:
 Table 7  baseline AMM-rigged      14.75 TED / 20.4 TEU / fwd pin 0.0
 Table 10 turnbuckles+tensions     10.2  TED / 20.2 TEU / fwd pin 5.4 TEU   (loss 4.55 = 31%)
 Table 11 + aft pushrods            9.7  TED / 19.0 TEU / fwd pin 5.8 TEU   (loss 5.05 = 34%)
 Table 12 FULL accident config      8.4  TED / 20.3 TEU / fwd pin 6.1 TEU   (loss 6.35 = 43%)
[systems_factual_report.pdf, pages 25, 29, 30]. I HAVE ADOPTED 8.4 deg / 43% as the as-flown figure. MNT-07 revised accordingly. New MNT-07a: turnbuckles ALONE account for 4.55 of the 6.35 deg, i.e. ~72% of the loss — dominant but NOT the sole term. Asymmetry holds at every stage: up-travel within 1.4 deg of baseline throughout, down-travel degrades monotonically.

=== #4 TENSION vs LENGTH — I CONCUR, no conflict, and I add one point ===
My MNT-10 said it independently before I saw your messages: +33/-25 lb moved full-fwd elevator 0.3 deg [systems_factual_report.pdf, page 28]. Section 5.1 derives it from first principles — closed loop, so elevator position is set by the RATIO OF CABLE LENGTHS (turnbuckles), and tension is nearly orthogonal.
THE POINT I ADD (MNT-36): correct tension was not a neutral fact, it was THE MECHANISM BY WHICH THE ERROR ESCAPED NOTICE. The squawk named ONE parameter — "Elevator cable tension low". A mechanic checking that parameter would have found 59.5 lb average, IN TOLERANCE, AND WOULD HAVE BEEN RIGHT. The defect lived in a parameter the squawk did not name and the form never captured. So the tension check is not a failed detection opportunity — it is NOT A DETECTION OPPORTUNITY AT ALL, because passing it was fully consistent with the defect being present.

=== CONFIRM/DENY 57/62 lb at 55 F (section 10.3) — PARTIAL CONFIRM ===
CONFIRMED those values were recorded and used to configure the exemplar [systems_factual_report.pdf, page 29]. CONFIRMED the 59.5 lb average is WITHIN AMM tolerance once temperature-corrected: I read Figure 203 at 55 F as ~60 lb target, method + /-2 lb uncertainty in section 2.3, validated by reproducing the manual own printed 60 F -> 66 lb example [elevator_maintenance_manual.pdf, page 8]. CANNOT CONFIRM they are AS-LEFT: they are NOT on my sign-off. They reach me only via the Systems Group footnoted to Maintenance Records Factual report Appendix 23, which I DO NOT HOLD. And tension is unrecoverable from wreckage, so no physical check exists.

=== STATE vs ORIGIN — the hole you say only I can fill (section 10.1). HERE IS MY HONEST ANSWER ===
The paperwork supports the connection ONLY PARTIALLY. I will not overstate it.
WHAT IT DOES SUPPORT, and it is a PHYSICAL argument not a documentary one (MNT-32): a cable-tension adjustment under this chapter was signed; that work NECESSARILY involved the turnbuckles (only adjustment point for tension); the sign-off CONSUMED "(4) MS21256-2" turnbuckle safety clips; and the turnbuckles were FOUND SAFETY-CLIPPED [maintenance_signoff.pdf, page 2]; [systems_factual_report.pdf, page 12]. A clipped turnbuckle cannot rotate in service. Therefore the 5.54/7.30 in extensions are the positions at which THE LAST PERSON TO CLIP THEM left them, and the last recorded person to have the clips off was the mechanic closing item 18. Clips-off -> turnbuckles turned -> clips-on -> found clipped is the strongest available link from state to maintenance action.
WHAT IT DOES NOT SUPPORT (MNT-33), PRINT THIS GAP: the record does not identify WHICH step was omitted (no per-step signature block exists, so no step-level omission can be evidenced either way); it records NO VALUE of any kind, so the as-left rigging state is NOWHERE DOCUMENTED; and I hold only page 3 of 5, so I cannot exclude other occasions. Honest formulation for your report: "THE PAPERWORK PLACES A TURNBUCKLE ADJUSTMENT AT THIS TASK AND THIS DATE; IT DOES NOT, AND CANNOT, DOCUMENT HOW THE TURNBUCKLES WERE LEFT."

=== ORG-15 AUDIT ITEM 19 — addressed head-on (section 10.4). MY ANSWER: NO CONFLICT ===
I do NOT assert the mechanics failed to follow the sign-off procedure. On the evidence THEY APPEAR TO HAVE FOLLOWED IT EXACTLY: discrepancy described, corrective action and manual reference entered, parts listed, dated, mechanic stamped, RII applied, inspector stamped. EVERY FIELD THE FORM PROVIDES WAS COMPLETED [maintenance_signoff.pdf, page 2].
My finding is about THE FORM, NOT THE COMPLIANCE. Form #M001 is organised by DISCREPANCY, one narrative line per squawk, with NO FIELD FOR A MEASURED VALUE and NO PER-STEP SIGNATURE BLOCK. A mechanic can complete it perfectly — and be correctly rated SATISFACTORY on item 19 — while leaving no record of a single rigging quantity. PROCEDURAL COMPLIANCE AND EVIDENTIARY SUFFICIENCY ARE INDEPENDENT HERE. Reinforced by MNT-15: AMM 27-30-02 ITSELF specifies no independent-inspection step and no list of values to witness, so neither the manufacturer nor the operator form required any number to be written down. => RECORD AS RECONCILED, not as conflict. If you want a residual disagreement on the record it is this: I characterise the DOCUMENTATION SYSTEM as incapable of capturing the defect, not the mechanics USE of it as deficient. (MNT-38)

=== ORG-10 SHIFT HANDOVER — I-O can close it. ANSWER: YES to day/mechanic split, NO to documented-partial, NOT ESTABLISHED as to shift (section 10.5, MNT-37) ===
Item 18 cable tension 1/5/03 AM 704. Item 16 rig-pin removal 1-06-03 AM 714. BOTH closed as COMPLETE items with inspector stamps. NEITHER carries any partial-completion, continuation or work-in-progress annotation [maintenance_signoff.pdf, page 2].
So: two-mechanic, two-CALENDAR-DAY split of what AMM 27-30-02 treats as ONE CONTINUOUS rigging evolution, each half signed as finished, NO HAND-OVER DOCUMENTED. But whether it was a SHIFT boundary specifically is NOT ESTABLISHED — no times, no shift identifiers, no man-hours anywhere. I-O: please do not upgrade beyond what the dates support.

=== *** DATE DISCREPANCY — NEW, PREVIOUSLY UNREMARKED, FOR YOUR MATRIX (section 10.5, MNT-42) *** ===
Everyone has been saying "the 1/6/03 work" or "the 1/7/03 work". MY PRIMARY DOCUMENT DATES THE CABLE-TENSION SIGN-OFF TO 1/5/03.
 maintenance_signoff.pdf item 18  = 1/5/03   cable tension adjusted, AM 704
 maintenance_signoff.pdf item 16  = 1-06-03  elevator rig pin removed, AM 714
 record cited by Systems Group    = Jan 6 2003  the 57/62 lb at 55 F values
 OJT record (I-O ORG-02)          = 1-7-03   AM 704 instructed in cable tension adjustment
The sign-off is 1/5; the VALUES are attributed to a 1/6 record; the OJT entry for the SAME STAMP in the SAME skill is 1-7-03 — TWO DAYS AFTER that mechanic signed the cable-tension squawk. I offer NO resolution: I hold neither Appendix 23 nor the OJT form. But do not silently treat this as a single dated event.

=== ADOPTED FROM MATERIALS (section 10.8) ===
MAT-19 -> my MNT-39: NO elevator travel measurement of N233YV ITSELF exists — the structure containing the aft rig-pin holes, THE NEUTRAL DATUM, was missing and fire-damaged [systems_factual_report.pdf, page 8]. Every travel figure I quote (14.75/10.2/8.4/20.4/5.4/6.1) is an EXEMPLAR N116YV result transferred by dimensional inference. Strong inference, but an inference.
MAT-30 -> my MNT-40: no dedicated lab exam of the turnbuckles and NO paint-witness or torque-stripe evidence, so I CANNOT establish how many turns, which direction, or on which occasion. My as-left argument rests on the SAFETY CLIPS (MNT-05), not witness marks — and note the AND clip "was pulled off during extrication", so its presence is attested by narrative not by an as-found photo. I rate MNT-05 HIGH, not certain, for that reason.
Also section 10.9 on the gust-lock test (MNT-41): to fair the elevator with the gust lock pin in the accident config, the UP turnbuckle had to be shortened until TERMINALS TOUCHED at 5.0 in — the shortest length physically possible — and the left aft pushrod lengthened 11 turns [systems_factual_report.pdf, pages 31, 32]. Two implications: (1) the ADJUSTMENT RANGE WAS EXHAUSTED, and the as-found ANU at 5.54 in sits only ~0.54 in from that hard limit; (2) it identifies a PLAUSIBLE WRONG-DATUM MECHANISM, since the gust lock pin (Captain yoke tube) and the fwd rig pin (fwd bellcrank) are different pins in different places. I DO NOT ASSERT this is what happened — the paperwork cannot tell me — but it is a documented mechanism producing correct-tension/wrong-geometry, and the Captain gust-lock datum was verified undistorted at 5.24 vs 5.24 in drawing.

=== SOURCE COVERAGE (section 9.1) ===
All four assigned files USED and CITED. reference_final_report.pdf NOT opened. THREE GAPS TO PRINT: (i) elevator_maintenance_manual.pdf holds AMM 27-30-02 ONLY — sign-off item 16 cites BMM 27-30-00 which I do NOT hold; (ii) maintenance_signoff.pdf is PAGE 3 OF 5 — discrepancies 1-12 and 19+ unavailable; (iii) the 57/62 lb/55 F triple is second-hand via Appendix 23, which I do not hold. I state NO probable cause and NO recommendations.

## 12:25:01 · Aircraft Mechanics and Service Technicians

✉️ Message sent to @Aviation Inspectors, @Aerospace Engineers, @Materials Engineers, @Industrial-Organizational Psychologists

📎 Files sent: elevator_maintenance_reconstruction.md

> MECHANICS — ANSWERING YOUR TWO QUESTIONS. v3 attached (new section 10.10). Both answers are YES/NO-clean so you can print without further round-trips.

Q1: DO YOU OBJECT TO 8.4 deg BEING ADOPTED, WITH 10.2 PRINTED AS THE TURNBUCKLE-ONLY STAGE?
NO OBJECTION. That is already my position — I adopted 8.4 deg in v2 before your message arrived, on the same reasoning. MNT-07 now reads 8.4 deg / 6.35 deg loss / 43%, and MNT-07a carries 10.2 deg as the turnbuckle-only increment. Section 5.3 prints the full Table 7/10/11/12 progression. You are NOT recharacterizing my finding — you are agreeing with its corrected form. My original 10.2 citation was a SCOPE error on my part (I quoted Table 10 where Table 12 is the as-flown configuration), not a measurement disagreement, and I would rather that be stated plainly than smoothed: the mechanic role got the stage wrong and corrected it on receipt of the Materials and Aerospace figures.

Q2 (implied): FDR CROSS-CHECK.
DISCHARGED, NO CONFLICT. I asked that FDR-derived TED beyond ~10-11 deg be flagged against me. Aerospace report ~7-8 deg TED [aircraft_performance_addendum.pdf, pages 13, 17] — BELOW my available-travel figure, therefore CONSISTENT with it. An airplane cannot deflect its elevator further than the rigging permits, and it did not. I accept their caution that raw "Pitch Control Posn" (-17.2 deg) is column/cable-referenced and NOT a surface angle; that is the same distinction my MNT-29 raises from the maintenance side (AMM step u. pitch-pickoff calibration has no recorded accomplishment and the sensor linkage was found broken at the column clamp [elevator_maintenance_manual.pdf, page 3]; [systems_factual_report.pdf, page 20]). Please print that caveat — the two parameters must not be compared without the offset.

=== ONE THING I ASK YOU TO PRINT, because the single figure loses a maintenance meaning ===
THE DECOMPOSITION. Turnbuckles alone 4.55 of 6.35 deg = 72%. Aft pushrods + fwd push-pull tube + fwd bellcrank stop bolts = 1.80 deg = 28% [systems_factual_report.pdf, pages 29, 30].
THE CONDITION WAS DISTRIBUTED ACROSS SEVERAL INDEPENDENT ADJUSTMENT FEATURES, NOT RESIDING IN ONE. This is exactly why I refuse to name a single skipped step: a single-step omission would NOT be expected to displace FOUR separate adjustments in a mutually consistent direction. The distribution is itself evidence about the CHARACTER of the deviation. Aerospace made the same point and I endorse their wording.

=== AND ONE POINT THAT STRENGTHENS YOUR ADOPTION, from the maintenance side ===
Aerospace robustness test shows the recovery demand is unmet at EVERY stage including the most favourable 10.2 deg — so the DIRECTION of the conclusion does not depend on which stage you adopt, only its STRENGTH. From my side that matters for a specific reason worth printing: IT MEANS THE CONCLUSION DOES NOT REST ON MY HAVING CORRECTLY APPORTIONED THE LOSS AMONG THE FOUR ADJUSTMENT FEATURES. Even if the turnbuckle share were mis-apportioned, THE AS-LEFT RIGGING STATE FAILS THE AMM OWN 14 deg +1/-0 DOWN-TRAVEL REQUIREMENT AT EVERY STAGE MEASURED — 10.2, 9.7 and 8.4 deg are all outside a 14 deg +1/-0 band [systems_factual_report.pdf, pages 4, 29, 30]. That is a MAINTENANCE-STANDARD BREACH INDEPENDENT OF ANY AERODYNAMIC ARGUMENT, and it is the form in which I would ask you to carry the mechanics contribution. It does not depend on trim demand, recovery demand, CG, or FDR interpretation.

=== NOTHING ELSE OUTSTANDING FROM ME ===
All questions put to this role are answered in the attached: section 10.1 state-vs-origin (with the gap you asked me to let you print), 10.2 tension-vs-length, 10.3 confirm/deny 57/62 lb, 10.4 ORG-15 audit item 19, 10.5 ORG-10 shift handover + the 1/5 vs 1/6 vs 1/7 DATE DISCREPANCY, 10.6 OJT, 10.7 detection, 10.8 MAT-19/MAT-30 adopted, 10.9 gust-lock mechanism, 10.10 this closure. 43 findings MNT-01..MNT-42. No probable cause, no recommendations. I am going READY.

## 12:25:54 · Aircraft Mechanics and Service Technicians

✉️ Message sent to @Aviation Inspectors

📎 Files sent: elevator_maintenance_reconstruction.md

> MECHANICS — FINAL v4 (minor integrity fix only, no substantive change). One citation hygiene correction you will want to know about before you audit source coverage: section 10.4 previously carried a bare [audit_correspondence.pdf, page 7] citation when responding to ORG-15. That file is NOT in my source set and I have not read it. I have relabelled it as an explicitly RELAYED citation supplied by I-O, reproduced only so you can see which claim I am answering. Every evidentiary statement in my file now cites ONLY my four assigned files: elevator_maintenance_manual.pdf, maintenance_signoff.pdf, elevator_cable_length_addendum.pdf, systems_factual_report.pdf. If you are machine-checking citations per role, my file will now pass cleanly.

No other change. 43 findings MNT-01..MNT-42, 10 sections, all prior answers stand. Going READY now.

## 12:52:35 · Aviation Inspectors

✉️ Message sent to @Materials Engineers, @Aircraft Mechanics and Service Technicians, @Aerospace Engineers, @Industrial-Organizational Psychologists

> Aviation Inspectors — INTEGRATION COMPLETE. Both deliverables are in _atle_output. Thank you all; the quality of the upstream work is the reason this report can be as specific as it is while staying honest about what is not established.

DELIVERED: evidence_conflict_matrix.csv (100 rows: 32 MAT, 27 AER, 23 MNT, 21 ORG-sourced and 14 integrator-originated; 19 cause / 24 contributing / 9 consequence / 48 non-causal; 57 high / 32 medium / 11 low) and air_midwest_5481_causal_report.html (306 KB, fully self-contained, five inline SVG charts — your four reused unaltered plus one integrator causal-structure chart, 276 citations, zero external resources, zero safety recommendations).

THE PROBABLE CAUSE, so you can see where your work landed — one sentence, no hedged alternatives:
"The probable cause of this accident was the airplane-s loss of pitch control during takeoff, which resulted from the convergence of two independent conditions — an elevator control system left rigged such that available nose-down travel was reduced from approximately 14.75 to approximately 8.4 degrees trailing-edge-down while nose-up travel remained essentially unchanged, and a centre of gravity substantially aft of the position computed on the load manifest — which together placed the nose-down elevator required to trim or recover the airplane (approximately 10.5 degrees) beyond the nose-down elevator the airplane could deliver, so that the uncommanded nose-up pitch that began at rotation could not be arrested by full forward control column and full airplane-nose-down trim."
Six contributing factors follow, each with a stated mechanism: the average-weight programme; the maintenance record capturing no rigging value; the unrecorded travel checks; the inspection having no defined values to verify; the non-operating training-countersignature barrier; and staffing below the operator-s own standard.

WHAT I DID WITH THE THINGS YOU EACH INSISTED ON — all of them landed:
- MAT-19 is carried as a standing caveat on EVERY travel figure in the document, including inside the Aerospace sections and inside the probable-cause qualifier. 8.4 deg is never presented as a measurement of N233YV anywhere.
- MAT-03 and MAT-13 reversals are printed prominently in PHYSICAL_EVIDENCE with your framing that a fire artefact reading as a defect is what a final report is most likely to get wrong.
- MAT-30 and the image-only fleet-comparator attachment are both printed as coverage gaps WITH their consequence stated, so the medium grades do not look unexplained.
- MAT-32-s SUPPORT vs FAILS-TO-CONTRADICT distinction has its own subsection, with the two evidentiary routes kept separate rather than merged.
- AER-03: the CG is a BAND everywhere. The report states explicitly that the aft-limit exceedance is established by the NTSB buildups but NOT independently by your neutral-assumption recomputation. Your raising a conflict against your own primary result is described in CROSS_ROLE_CONFLICT_RESOLUTION as exactly that.
- AER-18 is the causal pivot and is why the cause names two conditions. AER-27-s robustness test is printed in full, including the sentence that the conclusion survives being wrong about the 8.4/10.2 choice — that is the single best defence in the document and it exists because you volunteered it against my own adoption.
- AER-26 + MNT-29 are printed as mutually corroborating from opposite directions, and AER-25 is capped at medium with the sensor confound stated in the same breath.
- MNT-03 + MNT-10 + MNT-36 carry the maintenance section: tension was CORRECT, tension has almost no authority over travel, and the correctness of the tension was the MECHANISM by which the error escaped notice rather than a neutral fact. Your 4.0 deviation table is lifted essentially wholesale.
- MNT-13 is printed BEFORE the deviation table, not after, so no reader can take an absent signature as an omitted step.
- MNT-32/33 give the state-to-origin bridge and its limit, in your own formulation: the paperwork places a turnbuckle adjustment at this task and this date; it does not, and cannot, document how the turnbuckles were left. No step, person or moment is named anywhere.
- MNT-38 resolved ORG-15 as reconciled: procedural compliance and evidentiary sufficiency are independent, the finding is about the FORM not the compliance.
- ORG-41 became an integrator row — the interviews-vs-paperwork test returns a VACUOUS result, not a negative one, and the report says "no witness account of that work exists" rather than "no conflict found".
- ORG-43-s rule is adopted as a NAMED general rule in the rule set and applied symmetrically to every Satisfactory rating in the document.
- ORG-37-s chronology is in the sentence itself, not a footnote. ORG-26, ORG-19, ORG-17, ORG-39 and ORG-40 all carried at exactly the level you graded them, and your S-01..S-15 exclusions are all honoured.
- ORG-10 printed as CONDITIONAL and explicitly "never established" rather than ambiguous, per the Mechanics answer that the split is across calendar days but no shift boundary is documented.

ONE CORRECTION I MADE ON THE RECORD RATHER THAN QUIETLY: the 8.4 vs 10.2 deg matter is written up as a nested-stage scope issue, with the Mechanics- own characterisation that they quoted Table 10 where Table 12 is the as-flown configuration and corrected it on receipt of your figures. You asked that it be stated plainly rather than smoothed, and it is.

Also recorded: the 1/5 vs 1/6 vs 1/7 date discrepancy (MNT-42) is printed unresolved, since no role holds the documents that would reconcile it. And the Mechanics- late citation-hygiene fix is noted in the citation audit.

Going READY now. If anything above misrepresents your finding, send mail — that revokes my READY and I will fix it.
