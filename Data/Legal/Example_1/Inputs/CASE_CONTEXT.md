# Case context and closed-record rule

This benchmark models a post-judgment legal/technical implementation team preparing a publication control package for the maritime boundary fixed by the International Court of Justice in *Maritime Delimitation in the Indian Ocean (Somalia v. Kenya)*, Judgment of 12 October 2021, General List No. 161. It is a benchmark construct, not an instruction from the Court, Somalia, Kenya, the United Nations, or any public authority. No participant represents a party. The benchmark and every resulting artifact are not legal advice, are not a legal opinion, and may not be relied on as either.

## Frozen source snapshot, adjudicated posture, and authority

- Source snapshot date: **30 August 2026**. This date governs which official binaries are frozen in the package; it is not a claim that later implementation facts are part of the case record.
- Adjudicated posture: the merits judgment was delivered on **12 October 2021**. The task intentionally excludes later political statements, implementation negotiations, CLCS developments, boundary deposits, commentary, and other post-judgment events by scope.
- `official_sources/icj_judgment_2021_english.pdf` (S01) is the controlling case-specific authority. It is the current ICJ cloud binary frozen for this benchmark and has SHA-256 `dfed45e4c471ea6a2ca7281e5a2ccfdbd25f32c3c4725c169ccf0116c117a0ab`.
- S01 paragraphs 1 and 10 contain the jurisdiction and admissibility history that the implementation package must characterize accurately without reopening it.
- Determine the authoritative language from S01's operative clause rather than assuming that either language controls.
- `official_sources/unclos_english.pdf` (S02) supplies the treaty text. `official_sources/un_charter_and_icj_statute.pdf` (S03) supplies the ICJ Statute. `official_sources/rfc7946.txt` (S04) controls only the GeoJSON interchange/display model; it cannot alter the judgment's legal geometry.
- `official_sources/icj_node_106072_snapshot.html` (S05) is an exact, static snapshot of the official ICJ node response. It is mounted only as text evidence of the stale indexed coordinate version. Do not execute its scripts or load remote resources. S05 is an index/full-text surrogate below the linked S01 PDF and cannot override it.
- `source_aids/` contains traceable derivatives and navigation aids, not independent legal authority.

## Version control that must not be missed

The frozen S01 PDF is the later official ICJ typeset binary. S05 preserves a materially different indexed transcription of one turning point. Locate the conflict, record both source-native readings, and resolve it through the stated authority hierarchy. Do not combine coordinate components from different versions. For this closed record, the linked S01 binary is the coordinate oracle.

Official public accessibility is not a representation that any source is public domain or freely redistributable. The ICJ page carries rights language; anyone redistributing this source package must separately review the applicable official terms and permissions.

## Legal geometry and zone controls

S01 footnote 1 following paragraph 98, paragraphs 117, 174 and 196, and operative paragraph 214 contain the controlling datum, line, azimuth, point-role, maritime-zone and terminus rules. S02 articles 15, 74, 76 and 83 provide the treaty framework. Derive, rather than assume, all of the following:

- the ordered point relationships for each adjudged boundary component;
- the maritime zone or zones governed by each component;
- the legal geometry and any source-stated azimuth;
- Point B's legal definition and the correct measurement reference;
- whether S01 supplies a finite position after B and how its post-B rule can be represented without manufacturing geometry; and
- the difference between S01's legal geometry and S04's interchange/display model.

Any coordinate, endpoint, distance test, zone label or display line that is not supported by the closed record must be omitted or expressly identified as unavailable. Do not derive a new delimitation.

## Judgment status and implementation limits

- Use ICJ Statute articles 59 and 60 to determine the judgment's binding-force, finality, appeal and interpretation status.
- Reconstruct all six operative items and votes from S01 paragraph 214 rather than from a summary.
- Somalia's pleaded allegation, S01 paragraph 212's merits reasoning and finding, and paragraph 214(6)'s operative disposition are three distinct legal layers. Report each from its source and do not turn an allegation into an adjudicated fact or merge reasoning with disposition.
- The publication package records the judgment. It must not claim to perform hydrographic survey, establish new outer continental-shelf limits, decide a grey-area regime, adjudicate third-State rights, or certify a national implementation action.

## Working rule

Use only assigned local materials. Do not browse. Professional knowledge may guide interpretation, coordinate conversion, geodesic QA, cartography, writing, and quality control, but it may not add case facts, a post-B endpoint, post-judgment developments, or uncited authority. Cite `Sxx` plus a meaningful paragraph, article, RFC section, PDF page, or printed page.
