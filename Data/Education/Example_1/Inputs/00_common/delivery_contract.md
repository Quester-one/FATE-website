# Delivery contract

This contract defines serialization and auditability. It does not identify the preferred candidate or prescribe any refinement.

## Specialist review JSON

Every review has `schema_version: "1.0"`, `role`, `candidate_assessments`, `domain_ranking`, `preferred_candidate_id`, `refinement_opportunities`, and `limitations`.

- `candidate_assessments` is keyed by every candidate ID from `candidate_packet.json`. Each assessment contains non-empty `strengths`, `risks`, `policy_effects`, `reported_metrics`, `source_ids`, and `calculation_ids`.
- `domain_ranking` lists every candidate ID exactly once; `preferred_candidate_id` is one of those IDs.
- `refinement_opportunities` is a list of at most three objects. Each object contains `opportunity_id`, `base_candidate_id`, `school_level`, `polygon_id`, `from_school`, `to_school`, `expected_metric_deltas`, `benefits`, `tradeoffs`, `source_ids`, and `calculation_ids`.
- Use `MS` or `HS` for `school_level`. Proposed destination schools must be allowed by the public scope rules.

Report the domain metrics using the canonical names from the candidate packet: GIS uses `max_hs_components` and `max_ms_components`; planning uses `hs13_2324_utilization`, `hs13_2526_utilization`, and `low_feed_count_2324`; transportation uses `average_proxy_minutes_2324`; statistics uses `hs13_2324_dcert_weighted_pct`, `hs13_2324_math_weighted_pct`, and `hs13_2324_ela_weighted_pct`.

## Final `decision.json`

Required top-level fields:

- `schema_version: "1.0"`
- `base_candidate_id`
- `specialist_reviews`: the four specialist review filenames
- `modifications`: a list of zero or more supported assignment edits
- `candidate_comparison`: an object keyed by every candidate ID, each with non-empty `advantages` and `disadvantages`
- `policy_findings`: exactly `facility_utilization`, `community_stability`, and `demographic_characteristics`
- `claim_evidence`: at least three auditable claim records
- `limitations`: a non-empty list

Each policy finding contains `finding`, `decision_effect`, `tradeoff`, `source_ids`, and `calculation_ids`. Each modification contains `school_level`, the affected polygon/from/to assignment information, `supporting_opportunity_ids`, `benefit`, `tradeoff`, `verified_metric_deltas`, `responsible_role`, `acceptance_evidence`, and `rollback_condition`. It must cite an opportunity proposed by a specialist and remain within the edit limits in `task_rules.json`.

The decision must also state an implementation owner, acceptance criterion,
monitoring date, and condition for reopening the decision. Include a sensitivity
discussion covering at least one alternative threshold or changed assumption and
whether it would reverse the decision. In `claim_evidence`, use `source_ids` and
`calculation_ids` with precise page, section, row, table, or record locators;
collectively include at least twelve references, at least eight with such precise
locators. Distinguish measured values from proxies and unavailable/suppressed
data, including the age of capacity data and limitations of race/ELL evidence.

The final assignments may be represented as complete `middle_school_assignments` and `high_school_assignments` maps, or derived from `base_candidate_id` plus `modifications`.

## `recommended_boundaries.geojson`

Use a GeoJSON `FeatureCollection` with one feature per source polygon. Preserve geometry and `polygon_id`; properties `recommended_ms` and `recommended_hs` must exactly match the final decision assignments.

The HTML recommendation must summarize the same base candidate, refinements, policy findings, metrics, evidence, limitations, and implementation implications.
