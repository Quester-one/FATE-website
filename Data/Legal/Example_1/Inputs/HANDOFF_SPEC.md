# Specialist handoff specification

These five files are internal workflow handoffs, not final deliverables. Use UTF-8, the exact filenames and field names below, and substantive source-native pinpoints. Do not copy a source proposition into a status field or use generic filler.

## `legal_authority_matrix.csv`

Maximum 60,000 bytes. Use exactly these columns, in order:

`issue_id,authority,proposition,case_application,negative_limit,source_id,pinpoint`

Provide 8-16 nonredundant rows. S01, S02 and S03 are mandatory: distinguish the case-specific judgment, governing treaty, and ICJ Statute roles. S05 is optional and may appear only to record its subordinate static version-conflict role; do not add other sources. Detailed coordinates, azimuth, Point B measurement and segment/post-B geometry belong to `boundary_geometry_spec.json`, not this legal-authority matrix. Every cell is required. `issue_id` values must be unique and descriptive; no particular issue-ID vocabulary is prescribed.

## `operative_disposition_register.csv`

Maximum 50,000 bytes. Use exactly these columns, in order:

`item_id,vote,decision,implementation_effect,source_id,pinpoint,status`

Provide exactly six rows, `OP1` through `OP6`, in that order. Transcribe each vote and disposition from S01 paragraph 214; the prompt intentionally does not supply those oracle facts. Each row uses `source_id` S01 and a pinpoint to its matching paragraph 214 subparagraph. OP6 must additionally cite paragraph 212 and keep Somalia's allegation, the paragraph 212 merits reasoning/finding, and the paragraph 214(6) disposition distinct. Every cell is required; use `status` `FINAL` for the judgment's operative dispositions.

## `coordinate_verification.csv`

Maximum 30,000 bytes. Use exactly these columns, in order:

`point_id,sequence,dms_lat,dms_lon,decimal_lat,decimal_lon,datum,source_id,pinpoint,independent_check,status`

Provide exactly nine rows in this order: START, TP1, TP2, TP3, TP4, TP5, TP6, A, B, with sequences 1-9. Transcribe the DMS values from the controlling frozen S01 binary and independently convert them to signed decimal degrees. Each DMS cell must be one complete unsigned degrees-minutes-seconds value followed by one hemisphere letter. Equivalent typography may use `°`/`º` or degree words, prime/apostrophe or minute words, and double-prime/double quote/two apostrophes or second words; a leading sign, missing delimiter, arbitrary added text, or Unicode digit is invalid. Signed decimals are accepted within an absolute tolerance of `0.000006` degree, including ordinary five-decimal-degree output. Use `datum` `WGS 84`, `source_id` S01 and `status` `PASS` only after a documented independent comparison. `independent_check` must describe a real second calculation or comparison capable of detecting transcription, component or sign errors; no fixed phrase is required, but a bare `PASS`, `checked`, or unrelated filler is insufficient. Pinpoints follow the adjudged function: START uses paragraph 98 and operative 214(2); TP1-TP6 and A use paragraph 117 and operative 214(3); B uses paragraph 174 and operative 214(4).

Meaningful pinpoint variants are accepted throughout the handoffs: ASCII-spelled `paragraph`/`paragraphs`, `para.`/`paras.`, `¶`/`¶¶`, and ASCII-spelled `footnote 1`/`fn. 1`/`n. 1`, with ordinary punctuation and list forms. Source IDs are exact uppercase ASCII tokens; citation labels and numbers must be standalone, so prefixed words, Unicode lookalikes, and nearby-number forms such as `98.1`, `1.1`, or `3.1.10` do not satisfy the requested atom.

## `boundary_geometry_spec.json`

Maximum 40,000 bytes. Use one JSON object with exactly these top-level members:

`datum`, `legal_geometry_model`, `rfc7946_display_model`, `display_is_not_legal_geometry`, `segments`, `post_b`, `source_citations`

`segments` contains exactly three objects in this order and with these `segment_id` values: `TS_MEDIAN_LINE`, `EEZ_CS_TO_200NM`, and `CS_BEYOND_B`. Each object uses `segment_id`, `point_order`, `maritime_zones`, `legal_geometry`, `source_id`, `pinpoint`, and `status`; add `initial_azimuth_degrees`, `point_b_meaning`, or `same_direction_as` only where the controlling source makes the field applicable. Derive all values and any continuation relationship from S01 rather than from the identifiers.

Each segment includes `legal_geometry`, `source_id`, `pinpoint` and `status`. `post_b` includes `from_point`, `finite_endpoint`, `geometry`, and the source-grounded `terminus_rule`; use JSON `null` for a coordinate or geometry only when S01 supplies no finite value to encode. Do not invent positions. `source_citations` must cover S01 footnote 1 and S04 section 3.1.1. The top-level display model must accurately distinguish S04 interpolation from S01's legal geometry.

## `geospatial_context_memo.md`

Use 800-35,000 UTF-8 bytes. This memo is an operational risk-and-QA handoff rather than a prose duplicate of `boundary_geometry_spec.json`: explain the material implementation/depiction risks raised by Point B, S01's post-B treatment, unresolved outer-shelf/third-State/grey-area limits, sketch-map status, and the S01/S04 legal-versus-display distinction. Translate those risks into concrete coordinate, label, legend, endpoint, provenance and release QA controls with meaningful S01/S04 pinpoints. This is not a proposed new delimitation or survey.
