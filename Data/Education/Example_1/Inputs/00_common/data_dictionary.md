# HCPSS candidate-selection data dictionary

| Resource | Meaning |
|---|---|
| `candidate_packet.json` | Four complete supplied MS/HS candidate maps and canonical public metric summaries |
| `planning_polygons_base.geojson` | Frozen polygon geometries and current MS/HS assignments |
| `polygon_adjacency.json` | Positive shared-boundary adjacency derived from the visible geometries |
| `polygon_enrollment_base.csv` | Polygon-level enrollment projections and current assignments |
| `school_capacity_2022.csv` | School capacity reference with source metadata |
| `polygon_school_travel_matrix.csv` | Frozen polygon-to-school modeled proximity matrix |
| `proximity_method.json` | Semantics and provenance of the proximity proxy |
| `polygon_demographics_performance.csv` | Visible DC, Math, and ELA indicators; `*` means suppressed/unavailable |

The planning unit universe contains 710 actual polygon IDs. Do not replace the
IDs with row numbers. Elementary assignments are outside this task.

The data packet does not contain race/ethnicity or ELL fields. It also does not
contain an actual road network, traffic model, bus schedule, or verified
walking network.

The candidate labels A-D are input identifiers only. No label implies a
preferred outcome.
