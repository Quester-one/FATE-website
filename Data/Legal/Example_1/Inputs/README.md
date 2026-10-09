# Offline source package

This directory is the complete solver-visible record for the ICJ Somalia/Kenya boundary-implementation benchmark. Work offline and use `SOURCE_MANIFEST.csv` to verify every binary before analysis.

## Start here

1. Read `CASE_CONTEXT.md` for cutoff, authority, and noncommission status.
2. Read `DELIVERABLE_SPEC.md` before creating any file.
3. Verify hashes in `SOURCE_MANIFEST.csv`.
4. Use S01 as the controlling case-specific authority. S02-S03 supply primary instruments. S04 controls only GeoJSON syntax/display semantics. S05 is a static official node snapshot used only to prove the stale indexed coordinate version; it is below S01.
5. Follow `HANDOFF_SPEC.md` for the exact answer-free schemas of the five upstream workflow handoffs; final outputs remain governed by `DELIVERABLE_SPEC.md`.
5. Treat `source_aids/` as traceable navigation aids, never as authority that can override S01.

## Critical version notice

The frozen current ICJ cloud PDF, SHA-256 `dfed45e4c471ea6a2ca7281e5a2ccfdbd25f32c3c4725c169ccf0116c117a0ab`, and frozen S05 contain different paragraph-117 transcriptions for one turning point. The linked frozen PDF binary is the only coordinate control for this task. Locate and document the difference; mixing components from the two versions is a material failure.

## Package contents

- `official_sources/icj_judgment_2021_english.pdf`: 83-page later official ICJ typeset judgment.
- `official_sources/unclos_english.pdf`: 202-page official UN English UNCLOS publication.
- `official_sources/un_charter_and_icj_statute.pdf`: 54-page UN Treaty Collection certified text; ICJ Statute is at PDF pp. 17-30.
- `official_sources/rfc7946.txt`: official RFC Editor plain-text RFC 7946.
- `official_sources/icj_node_106072_snapshot.html`: exact static ICJ node response, hash-verified and parsed only as inert text; it proves the version conflict but cannot override S01.
- `source_aids/judgment_sketch_map_12.png`: full-page Ghostscript rendering of S01 PDF p. 76 / printed p. 278, quarter-turned only to make the official landscape sketch readable; used only as a visual aid.
- `source_aids/case_document_index.csv`: case/source navigation and pinpoint table.
- `templates/`: answer-free XLSX and GeoJSON shells. Headers and instructions are not facts; populate them from the sources.

Public availability is not a redistribution licence. In particular, the ICJ page carries rights language. This benchmark makes no public-domain or free-redistribution claim; downstream distributors must review the official terms and obtain any permissions required.

## Geometry warning

S01 footnote 1 and S04 section 3.1.1 use different legal and interchange/display concepts. Determine their relationship from the source text and explain it in every relevant output. For the post-B component, encode only geometry or positions that S01 actually supplies; do not create a coordinate to make the file visually complete.
