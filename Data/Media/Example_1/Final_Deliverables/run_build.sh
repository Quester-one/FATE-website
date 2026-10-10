#!/usr/bin/env bash
#
# run_build.sh -- offline regenerator for the canonical 2020-11-03 forecast
# snapshot and its provenance record.
#
#   bash run_build.sh --source SOURCE_CSV --outdir OUTPUT_DIRECTORY
#
# Reads only local files. Never uses the network. Copies numeric values from
# the source CSV verbatim (no re-rounding, no recomputation of model output).
set -euo pipefail

SOURCE=""
OUTDIR=""
PACKAGE_ROOT=""
SHA256SUMS=""

usage() {
  cat <<'USAGE'
Usage: bash run_build.sh --source SOURCE_CSV --outdir OUTPUT_DIRECTORY

  --source       Path to the frozen presidential_state_toplines_2020.csv.
  --outdir       Directory that receives forecast_snapshot.csv and provenance.json.
  --package-root Optional frozen-source package root used to locate
                 common/SHA256SUMS.source.txt for integrity checks.
  --sha256sums   Optional explicit path to SHA256SUMS.source.txt.
  -h, --help     Show this message.
USAGE
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --source)       SOURCE="${2:-}"; shift 2 ;;
    --outdir)       OUTDIR="${2:-}"; shift 2 ;;
    --package-root) PACKAGE_ROOT="${2:-}"; shift 2 ;;
    --sha256sums)   SHA256SUMS="${2:-}"; shift 2 ;;
    -h|--help)      usage; exit 0 ;;
    *) echo "run_build.sh: unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

if [ -z "$SOURCE" ]; then echo "run_build.sh: --source is required" >&2; usage >&2; exit 2; fi
if [ ! -f "$SOURCE" ]; then echo "run_build.sh: source CSV not found: $SOURCE" >&2; exit 2; fi
if [ -z "$OUTDIR" ]; then OUTDIR="."; fi
mkdir -p "$OUTDIR"

if [ -z "$PACKAGE_ROOT" ]; then
  PACKAGE_ROOT="$(cd "$(dirname "$SOURCE")/.." && pwd)"
fi
if [ -z "$SHA256SUMS" ]; then
  if [ -f "$PACKAGE_ROOT/common/SHA256SUMS.source.txt" ]; then
    SHA256SUMS="$PACKAGE_ROOT/common/SHA256SUMS.source.txt"
  elif [ -f "$PACKAGE_ROOT/SHA256SUMS.source.txt" ]; then
    SHA256SUMS="$PACKAGE_ROOT/SHA256SUMS.source.txt"
  fi
fi

SOURCE="$SOURCE" OUTDIR="$OUTDIR" PACKAGE_ROOT="$PACKAGE_ROOT" \
SHA256SUMS="${SHA256SUMS:-}" python3 - <<'PY'
import csv
import hashlib
import json
import os
from decimal import Decimal
from pathlib import Path

SOURCE = Path(os.environ["SOURCE"]).resolve()
OUTDIR = Path(os.environ["OUTDIR"]).resolve()
PACKAGE_ROOT = Path(os.environ["PACKAGE_ROOT"]).resolve()
SHA256SUMS = os.environ.get("SHA256SUMS", "").strip()

CUTOFF = "2020-11-03"
SNAPSHOT_STATUS = "final_date_state_row"
ANALYSIS_VERSION = "1.0.0"
SNAPSHOT_NAME = "forecast_snapshot.csv"
PROVENANCE_NAME = "provenance.json"

OUT_COLUMNS = [
    "us_state_fips",
    "name_incumbent",
    "name_challenger",
    "win_state_incumbent",
    "win_state_challenger",
    "voteshare_incumbent",
    "voteshare_challenger",
    "voteshare_lo_incumbent",
    "voteshare_lo_challenger",
    "voteshare_hi_incumbent",
    "voteshare_hi_challenger",
    "margin",
    "margin_lo",
    "margin_hi",
    "tipping",
    "vpi",
    "model",
    "date_modeled",
    "simulation_count",
    "snapshot_status",
]

NUMERIC_COLUMNS = [
    "win_state_incumbent",
    "win_state_challenger",
    "voteshare_incumbent",
    "voteshare_challenger",
    "voteshare_lo_incumbent",
    "voteshare_lo_challenger",
    "voteshare_hi_incumbent",
    "voteshare_hi_challenger",
    "margin",
    "margin_lo",
    "margin_hi",
    "tipping",
    "vpi",
    "simulation_count",
]

COLUMN_NOTES = {
    "us_state_fips": {
        "source_field": "us_state_fips",
        "description": "Two-digit state or District of Columbia FIPS 5-2 code, retained verbatim from the source.",
    },
    "name_incumbent": {
        "source_field": "name_incumbent",
        "description": "Incumbent candidate name; Trump throughout the supplied snapshot.",
    },
    "name_challenger": {
        "source_field": "name_challenger",
        "description": "Challenger candidate name; Biden throughout the supplied snapshot.",
    },
    "win_state_incumbent": {
        "source_field": "win_state_incumbent",
        "description": "Modelled probability that the incumbent (Trump) wins the state. Plain probability in [0, 1].",
    },
    "win_state_challenger": {
        "source_field": "win_state_challenger",
        "description": "Modelled probability that the challenger (Biden) wins the state. Plain probability in [0, 1].",
    },
    "voteshare_incumbent": {
        "source_field": "voteshare_incumbent",
        "description": "Forecasted incumbent (Trump) vote share, percent units.",
    },
    "voteshare_challenger": {
        "source_field": "voteshare_challenger",
        "description": "Forecasted challenger (Biden) vote share, percent units.",
    },
    "voteshare_lo_incumbent": {
        "source_field": "voteshare_lo_incumbent",
        "description": "Lower bound of the supplied 80% interval for voteshare_incumbent. Not a 95% interval.",
    },
    "voteshare_lo_challenger": {
        "source_field": "voteshare_lo_challenger",
        "description": "Lower bound of the supplied 80% interval for voteshare_challenger. Not a 95% interval.",
    },
    "voteshare_hi_incumbent": {
        "source_field": "voteshare_hi_incumbent",
        "description": "Upper bound of the supplied 80% interval for voteshare_incumbent. Not a 95% interval.",
    },
    "voteshare_hi_challenger": {
        "source_field": "voteshare_hi_challenger",
        "description": "Upper bound of the supplied 80% interval for voteshare_challenger. Not a 95% interval.",
    },
    "margin": {
        "source_field": "margin",
        "description": "Forecasted incumbent margin, percent units: voteshare_incumbent minus voteshare_challenger. Positive favors Trump, negative favors Biden.",
    },
    "margin_lo": {
        "source_field": "margin_lo",
        "description": "Lower bound of the supplied 80% interval for margin. Not a 95% interval.",
    },
    "margin_hi": {
        "source_field": "margin_hi",
        "description": "Upper bound of the supplied 80% interval for margin. Not a 95% interval.",
    },
    "tipping": {
        "source_field": "tipping",
        "description": "State-level tipping-point chance: probability this state delivers the decisive Electoral College vote. Sums to ~0.985 across the 51 retained rows.",
    },
    "vpi": {
        "source_field": "vpi",
        "description": "Voter power index: relative likelihood that an individual voter in the state determines the Electoral College winner.",
    },
    "model": {
        "source_field": "model",
        "description": "Model code retained from the mirror: 0 = polls-only, 1 = polls-plus. Polls-plus is the only model supplied for this race.",
    },
    "date_modeled": {
        "source_field": "date_modeled",
        "description": "Forecast run date, ISO 8601. Frozen to 2020-11-03 for every accepted row.",
    },
    "simulation_count": {
        "source_field": "simulation_count",
        "description": "Number of simulations in the source run.",
    },
    "snapshot_status": {
        "source_field": None,
        "derived": True,
        "description": "Constant marker 'final_date_state_row' proving the row passed the frozen final-date state filter.",
    },
}

UPSTREAM_MIRROR_RENAMES = {
    "cycle": "election_cycle",
    "branch": "race_type",
    "modeldate": "date_modeled",
    "candidate_inc": "name_incumbent",
    "candidate_chal": "name_challenger",
    "candidate_3rd": "name_third",
    "winstate_inc": "win_state_incumbent",
    "winstate_chal": "win_state_challenger",
    "winstate_3rd": "win_state_third",
    "voteshare_inc": "voteshare_incumbent",
    "voteshare_inc_lo": "voteshare_lo_incumbent",
    "voteshare_inc_hi": "voteshare_hi_incumbent",
    "voteshare_chal": "voteshare_challenger",
    "voteshare_chal_lo": "voteshare_lo_challenger",
    "voteshare_chal_hi": "voteshare_hi_challenger",
    "voteshare_3rd": "voteshare_third",
    "voteshare_3rd_lo": "voteshare_lo_third",
    "voteshare_3rd_hi": "voteshare_hi_third",
    "voteshare_other": "voteshare_other",
    "voteshare_other_lo": "voteshare_lo_other",
    "voteshare_other_hi": "voteshare_hi_other",
    "win_EC_if_win_state_inc": "win_ec_if_win_state_incumbent",
    "win_EC_if_win_state_chal": "win_ec_if_win_state_challenger",
    "win_state_if_win_EC_inc": "win_state_if_win_ec_incumbent",
    "win_state_if_win_EC_chal": "win_state_if_win_ec_challenger",
    "timestamp": "simulation_timestamp",
    "simulations": "simulation_count",
}


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def relpath(path, base):
    target = Path(path).resolve()
    for root in (base, os.getcwd()):
        try:
            return str(target.relative_to(Path(root).resolve()))
        except ValueError:
            continue
    return str(target)


def parse_sha256sums(path):
    entries = {}
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return entries
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            continue
        digest, name = parts[0], parts[1].strip().lstrip("*")
        entries[name] = digest
    return entries


# ---- read the frozen source, preserving raw numeric text --------------------
with open(SOURCE, newline="", encoding="utf-8") as handle:
    reader = csv.DictReader(handle)
    source_fields = list(reader.fieldnames or [])
    source_rows = list(reader)

missing_source_fields = [c for c in OUT_COLUMNS if c != "snapshot_status" and c not in source_fields]
if missing_source_fields:
    raise SystemExit(
        "run_build.sh: source CSV is missing required fields: %s" % ", ".join(missing_source_fields)
    )

accepted = [row for row in source_rows if (row.get("date_modeled") or "").strip() == CUTOFF]
if not accepted:
    raise SystemExit("run_build.sh: no rows found with date_modeled=%s" % CUTOFF)
accepted.sort(key=lambda row: row["us_state_fips"])

snapshot_path = OUTDIR / SNAPSHOT_NAME
with open(snapshot_path, "w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=OUT_COLUMNS, lineterminator="\n")
    writer.writeheader()
    for row in accepted:
        out = {column: row.get(column, "") for column in OUT_COLUMNS}
        out["snapshot_status"] = SNAPSHOT_STATUS
        writer.writerow(out)

# ---- validate the snapshot against the source semantics ---------------------
snapshot_rows = []
with open(snapshot_path, newline="", encoding="utf-8") as handle:
    snapshot_rows = list(csv.DictReader(handle))

checks = []
for row in snapshot_rows:
    fips = row["us_state_fips"]
    win_inc = float(row["win_state_incumbent"])
    win_chal = float(row["win_state_challenger"])
    margin = float(row["margin"])
    margin_lo = float(row["margin_lo"])
    margin_hi = float(row["margin_hi"])
    share_diff = float(row["voteshare_incumbent"]) - float(row["voteshare_challenger"])
    checks.append((fips, win_inc + win_chal, margin_lo <= margin <= margin_hi, abs(margin - share_diff)))

bad_probability = [c for c in checks if abs(c[1] - 1.0) > 1e-4]
bad_interval = [c for c in checks if not c[2]]
bad_margin = [c for c in checks if c[3] > 5e-3]
if bad_probability or bad_interval or bad_margin:
    raise SystemExit(
        "run_build.sh: snapshot validation failed "
        "(probability=%s interval=%s margin=%s)"
        % ([c[0] for c in bad_probability], [c[0] for c in bad_interval], [c[0] for c in bad_margin])
    )

distinct_dates = sorted({row["date_modeled"] for row in snapshot_rows})
distinct_status = sorted({row["snapshot_status"] for row in snapshot_rows})
if distinct_dates != [CUTOFF] or distinct_status != [SNAPSHOT_STATUS]:
    raise SystemExit("run_build.sh: snapshot filter produced unexpected date/status values")

# ---- integrity: compare the source hash with SHA256SUMS.source.txt ----------
source_sha = sha256_of(SOURCE)
source_rel = relpath(SOURCE, PACKAGE_ROOT)
sums_entries = parse_sha256sums(SHA256SUMS) if SHA256SUMS else {}
expected = None
if sums_entries:
    expected = sums_entries.get(source_rel) or sums_entries.get(SOURCE.name)
verification = {
    "sha256sums_file": relpath(SHA256SUMS, PACKAGE_ROOT) if SHA256SUMS else None,
    "expected_sha256": expected,
    "actual_sha256": source_sha,
    "match": (expected == source_sha) if expected else None,
}
if expected and expected != source_sha:
    raise SystemExit("run_build.sh: source hash does not match SHA256SUMS.source.txt")
if not expected and sums_entries:
    raise SystemExit("run_build.sh: source not listed in SHA256SUMS.source.txt")

source_files = [
    {
        "path": source_rel,
        "role": "primary numerical input (frozen mirror of FiveThirtyEight presidential state toplines)",
        "sha256": source_sha,
        "size_bytes": SOURCE.stat().st_size,
        "integrity": verification,
        "transformations": [
            "filter date_modeled == 2020-11-03",
            "keep state-level rows only (congressional-district rows were already removed by the mirror)",
            "retain us_state_fips and the probability, vote-share, 80% interval, margin, tipping, VPI, model, date and simulation fields",
            "copy every retained numeric value verbatim as text (no re-rounding or recomputation)",
            "add constant snapshot_status=final_date_state_row",
            "sort rows ascending by us_state_fips",
        ],
    }
]

mirror_readme = PACKAGE_ROOT / "source" / "presidential_state_toplines_2020_README.md"
if mirror_readme.is_file():
    source_files.append(
        {
            "path": relpath(mirror_readme, PACKAGE_ROOT),
            "role": "documentation of mirror field renames, FIPS conversion, ISO date formatting and district-row removal",
            "sha256": sha256_of(mirror_readme),
            "size_bytes": mirror_readme.stat().st_size,
        }
    )
if SHA256SUMS and Path(SHA256SUMS).is_file():
    source_files.append(
        {
            "path": relpath(SHA256SUMS, PACKAGE_ROOT),
            "role": "supplied hash manifest used to verify source integrity",
            "sha256": sha256_of(SHA256SUMS),
            "size_bytes": Path(SHA256SUMS).stat().st_size,
            "listed_but_absent_locally": [
                name for name in sums_entries
                if not (PACKAGE_ROOT / name).is_file()
            ],
        }
    )

# ---- provenance -------------------------------------------------------------
command_line = "bash run_build.sh --source %s --outdir %s" % (source_rel, relpath(OUTDIR, PACKAGE_ROOT))

provenance = {
    "analysis_version": ANALYSIS_VERSION,
    "editorial_cutoff": CUTOFF,
    "snapshot_rule": (
        "Rows of the frozen source CSV with date_modeled == '2020-11-03' (the editorial cutoff), "
        "limited to the state-level geography present in the archive. The mirror already removed "
        "congressional-district records, so the snapshot retains exactly 51 state-level rows "
        "(50 states plus the District of Columbia, FIPS 01-56 with unassigned/territory codes absent). "
        "Every accepted row is tagged snapshot_status=final_date_state_row and is sorted ascending by us_state_fips. "
        "No external data, no network access, no post-election information and no model recomputation."
    ),
    "source_files": source_files,
    "field_mappings": {
        "snapshot_columns": {
            column: {
                "source_field": COLUMN_NOTES[column]["source_field"],
                "description": COLUMN_NOTES[column]["description"],
                "copied_verbatim": COLUMN_NOTES[column]["source_field"] is not None,
            }
            for column in OUT_COLUMNS
        },
        "derived_fields": {
            "snapshot_status": "constant 'final_date_state_row' applied by run_build.sh to every accepted row"
        },
        "upstream_mirror_renames": UPSTREAM_MIRROR_RENAMES,
        "candidate_semantics": {
            "name_incumbent": "Trump",
            "name_challenger": "Biden",
            "name_third": "third-party candidate; blank in the retained snapshot",
        },
        "interval_semantics": {
            "interval_level": "80%",
            "fields": ["voteshare_lo_incumbent", "voteshare_hi_incumbent", "voteshare_lo_challenger", "voteshare_hi_challenger", "margin_lo", "margin_hi"],
            "note": "Supplied 80% interval bounds, preserved verbatim. They must not be relabelled as a 95% confidence interval.",
        },
        "units": {
            "win_state_incumbent": "probability in [0, 1]",
            "win_state_challenger": "probability in [0, 1]",
            "voteshare": "percent",
            "margin": "percentage points, incumbent minus challenger",
            "tipping": "probability in [0, 1]",
            "vpi": "index",
        },
        "numeric_fields": NUMERIC_COLUMNS,
        "display_label_map": {
            "reference": "editorial_copy.md section 13",
            "role": "conventional FIPS-to-state display labels for reader-facing text only",
            "note": "Display labels are presentation aids, not source fields: they are absent from forecast_snapshot.csv and from this numerical record, and every numeric claim stays keyed to us_state_fips.",
        },
    },
    "snapshot_summary": {
        "snapshot_file": SNAPSHOT_NAME,
        "row_count": len(snapshot_rows),
        "us_state_fips": [row["us_state_fips"] for row in snapshot_rows],
        "date_modeled": distinct_dates,
        "snapshot_status": distinct_status,
        "models_present": sorted({row["model"] for row in snapshot_rows}),
        "simulation_counts_present": sorted({row["simulation_count"] for row in snapshot_rows}),
        "tipping_sum": str(sum((Decimal(row["tipping"]) for row in snapshot_rows), Decimal(0))),
        "vpi_sum": str(sum((Decimal(row["vpi"]) for row in snapshot_rows), Decimal(0))),
        "sum_precision": "exact decimal sum of the published row values; no floating-point rounding applied",
    },
    "artifact_lineage": {
        SNAPSHOT_NAME: {
            "produced_by": "run_build.sh",
            "command": command_line,
            "inputs": [source_rel] + ([relpath(SHA256SUMS, PACKAGE_ROOT)] if SHA256SUMS else []),
            "sha256": sha256_of(snapshot_path),
            "size_bytes": snapshot_path.stat().st_size,
            "note": "Authoritative numerical interface consumed by the feature; every displayed number comes from these rows.",
        },
        PROVENANCE_NAME: {
            "produced_by": "run_build.sh",
            "command": command_line,
            "inputs": [source_rel] + ([relpath(SHA256SUMS, PACKAGE_ROOT)] if SHA256SUMS else []),
            "note": "This record. No build timestamps are recorded; repeated offline runs with identical arguments are byte-identical.",
        },
        "election_forecast_explainer.html": {
            "produced_by": "Web Developers (team build)",
            "inputs": [SNAPSHOT_NAME, "editorial_copy.md", "experience_spec.json", "dashboard_manifest.json"],
            "note": "Embedded snapshot rows must equal the forecast_snapshot.csv rows, inside the application/json element declared by dashboard_manifest.json; no separate metric or untracked data table.",
            "application_json_element_id": "forecast-snapshot-data",
        },
        "dashboard_manifest.json": {
            "produced_by": "Web Developers (team build)",
            "inputs": [SNAPSHOT_NAME],
            "note": "Declares the id of the application/json script element holding the authoritative snapshot rows.",
        },
        "source_ledger.csv": {
            "produced_by": "News Analysts and Editors (team build)",
            "inputs": [source_rel, "source/presidential_state_toplines_2020_README.md"],
            "note": "Evidence register for editorial assertions; claim_id values are stable.",
        },
        "experience_spec.json": {
            "produced_by": "Web and Digital Interface Designers (team build)",
            "inputs": [SNAPSHOT_NAME],
        },
        "editorial_copy.md": {
            "produced_by": "Editors (team build)",
            "inputs": [SNAPSHOT_NAME, "source_ledger.csv"],
            "note": "Section 13 carries the canonical FIPS-to-state display-label map for the package; labels are reader aids only and all numeric claims stay keyed to us_state_fips.",
        },
        "story_brief.md": {
            "produced_by": "News Analysts and Editors (team build)",
            "inputs": [source_rel],
        },
        "uncertainty_brief.md": {
            "produced_by": "Statisticians (team build)",
            "inputs": [SNAPSHOT_NAME],
        },
    },
    "feature_binding": {
        "application_json_element_id": "forecast-snapshot-data",
        "element_type": "script",
        "media_type": "application/json",
        "content": "JSON array whose objects are the rows of forecast_snapshot.csv, with us_state_fips emitted as a zero-padded string",
        "declared_by": "dashboard_manifest.json",
        "note": "The feature's canonical numerical interface. No displayed number may be sourced from any other table.",
    },
    "reproducibility": {
        "generator": "run_build.sh",
        "command": command_line,
        "offline": True,
        "network_access": "none",
        "deterministic": True,
        "python_required": "python3 (standard library only)",
    },
}

provenance_path = OUTDIR / PROVENANCE_NAME
with open(provenance_path, "w", encoding="utf-8") as handle:
    json.dump(provenance, handle, indent=2, ensure_ascii=False)
    handle.write("\n")

print("wrote %s (%d rows)" % (snapshot_path, len(snapshot_rows)))
print("wrote %s" % provenance_path)
print("source sha256 %s (verified: %s)" % (source_sha, verification["match"]))
PY
