# HCPSS candidate-selection calculation rules

All assignment keys are the actual `polygon_id` values in the 710-row source
universe. The IDs are not assumed to be consecutive. Every candidate and final
plan has exactly one MS and one HS assignment for every polygon.

Use the supplied `plan_metrics.py` for reproducible calculations. Its output is
descriptive evidence, not a hidden ranking.

## Enrollment and capacity

For each school and year, sum numeric enrollment cells assigned to that school.
The utilization is available enrollment divided by the supplied capacity
reference. A `*` cell is unavailable and is excluded from both numerator and
any coverage count. The 90%-100% interval is the Policy 6010 planning target;
90%-110% is an alert/feasibility range, not the same claim.

## Feeder and stability

For each observed MS-to-HS pair, divide available 2023-24 students in that pair
by the total available 2023-24 students assigned to the receiving HS. A share
strictly below 15% is a low feeder. Moved polygons are counted separately by
level against current assignment; available moved students exclude suppressed
enrollment cells.

## Geometry

Use the positive shared-boundary adjacency graph. Point-only contacts are not
adjacency. Count connected components separately for every MS and HS service
area.

## Transportation

Use `polygon_school_travel_matrix.csv` and the 2023-24 HS enrollment weights for
the reported average proxy minutes. These values are a frozen centroid/proximity
proxy and must not be described as road, traffic, bus, or verified walking time.

## Statistics

For DC, Math, and ELA, aggregate the visible percentage by the relevant
2023-24 enrollment weight. Suppressed percentage cells are excluded and their
counts are reported. Race/ethnicity and ELL are not present in the visible
data and must be reported as limitations.

## Local edits

An edit is one `(school_level, polygon_id)` pair whose destination differs from
the declared base candidate. The `from_school` value must equal the base map.
The final map is reconstructed by applying edits in order to the base map;
duplicate edit keys and undeclared changes are invalid.
