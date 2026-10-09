"""Standard-library metrics for the HCPSS candidate-selection task.

This module is deliberately public and contains no historical reference rule.
It can calculate metrics for any complete MS/HS assignment map supplied by a
solver or reviewer.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


DATA_ROOT = Path(__file__).resolve().parents[1]


def _number(value):
    if value is None:
        return None
    text = str(value).strip()
    if not text or text == "*":
        return None
    if text.endswith("%"):
        text = text[:-1]
    try:
        return float(text)
    except ValueError:
        return None


def load_records(root: Path = DATA_ROOT):
    with (root / "03_planning/polygon_enrollment_base.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def load_capacity(root: Path = DATA_ROOT):
    with (root / "03_planning/school_capacity_2022.csv").open(encoding="utf-8", newline="") as fh:
        return {row["school_id"]: _number(row["capacity"]) for row in csv.DictReader(fh)}


def load_statistics(root: Path = DATA_ROOT):
    with (root / "05_statistics/polygon_demographics_performance.csv").open(encoding="utf-8", newline="") as fh:
        return {str(row["polygon_id"]): row for row in csv.DictReader(fh)}


def load_travel(root: Path = DATA_ROOT):
    with (root / "04_transport/polygon_school_travel_matrix.csv").open(encoding="utf-8", newline="") as fh:
        return {
            (str(row["polygon_id"]), row["school_id"]): _number(row["proxy_minutes"])
            for row in csv.DictReader(fh)
        }


def load_adjacency(root: Path = DATA_ROOT):
    data = json.loads((root / "02_gis/polygon_adjacency.json").read_text(encoding="utf-8"))
    graph = {str(node): set() for node in data.get("nodes", [])}
    for edge in data.get("edges", []):
        if isinstance(edge, list) and len(edge) == 2:
            left, right = str(edge[0]), str(edge[1])
            if left in graph and right in graph:
                graph[left].add(right)
                graph[right].add(left)
    return graph


def current_maps(records):
    return (
        {str(int(row["polygon_id"])): row["current_ms"] for row in records},
        {str(int(row["polygon_id"])): row["current_hs"] for row in records},
    )


def validate_assignments(ms, hs, records=None):
    records = records or load_records()
    ids = {str(int(row["polygon_id"])) for row in records}
    if set(ms) != ids or set(hs) != ids:
        return False
    scope = json.loads((DATA_ROOT / "00_common/scope_rules.json").read_text(encoding="utf-8"))
    return (
        set(ms.values()) <= set(scope["middle_school_assignment_ids"])
        and set(hs.values()) <= set(scope["high_school_assignment_ids"])
        and all(isinstance(value, str) and value for value in ms.values())
        and all(isinstance(value, str) and value for value in hs.values())
    )


def _school_metrics(records, assignments, level, capacities, year):
    enrollment_field = f"{level.lower()}_{year}"
    result = {}
    for school in sorted(set(assignments.values())):
        available = 0.0
        available_polygons = 0
        suppressed_polygons = 0
        for row in records:
            if assignments[str(int(row["polygon_id"]))] != school:
                continue
            value = _number(row.get(enrollment_field))
            if value is None:
                suppressed_polygons += 1
            else:
                available += value
                available_polygons += 1
        capacity = capacities.get(school)
        result[school] = {
            "available_enrollment": round(available, 6),
            "available_polygon_count": available_polygons,
            "suppressed_polygon_count": suppressed_polygons,
            "capacity": capacity,
            "utilization": round(available / capacity, 9) if capacity else None,
        }
    return result


def _component_counts(assignments, graph):
    result = {}
    for school in sorted(set(assignments.values())):
        nodes = {key for key, value in assignments.items() if value == school}
        seen = set()
        count = 0
        for node in nodes:
            if node in seen:
                continue
            count += 1
            stack = [node]
            seen.add(node)
            while stack:
                current = stack.pop()
                for neighbor in graph.get(current, ()) & nodes:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
        result[school] = count
    return result


def _feeder_metrics(records, ms, hs):
    receiving_total = defaultdict(float)
    pair_total = defaultdict(float)
    for row in records:
        value = _number(row.get("hs_2324"))
        if value is None:
            continue
        key = str(int(row["polygon_id"]))
        receiving_total[hs[key]] += value
        pair_total[(ms[key], hs[key])] += value
    pairs = {}
    low_count = 0
    for (middle, high), value in sorted(pair_total.items()):
        share = value / receiving_total[high] if receiving_total[high] else None
        low = bool(share is not None and share < 0.15)
        low_count += int(low)
        pairs[f"{middle} -> {high}"] = {
            "available_students": round(value, 6),
            "receiving_hs_share": round(share, 9) if share is not None else None,
            "low_feed": low,
        }
    return {"pairs": pairs, "low_feed_count": low_count}


def _weighted_statistics(records, assignments, level, stats, field):
    enrollment_field = f"{level.lower()}_2324"
    result = {}
    for school in sorted(set(assignments.values())):
        numerator = 0.0
        denominator = 0.0
        available = 0
        suppressed = 0
        for row in records:
            key = str(int(row["polygon_id"]))
            if assignments[key] != school:
                continue
            value = _number(stats.get(key, {}).get(field))
            weight = _number(row.get(enrollment_field))
            if value is None:
                suppressed += 1
                continue
            available += 1
            if weight is not None:
                numerator += value * weight
                denominator += weight
        result[school] = {
            "weighted_pct": round(numerator / denominator, 9) if denominator else None,
            "available_polygon_count": available,
            "suppressed_polygon_count": suppressed,
        }
    return result


def _proxy_metrics(records, hs, travel):
    weighted = 0.0
    total = 0.0
    per_polygon = {}
    for row in records:
        key = str(int(row["polygon_id"]))
        enrollment = _number(row.get("hs_2324"))
        minutes = travel.get((key, hs[key]))
        if minutes is None:
            continue
        per_polygon[key] = minutes
        if enrollment is not None:
            weighted += enrollment * minutes
            total += enrollment
    return {
        "weighted_average_minutes": round(weighted / total, 9) if total else None,
        "polygon_proxy_minutes": per_polygon,
    }


def calculate(ms, hs, root: Path = DATA_ROOT):
    records = load_records(root)
    capacities = load_capacity(root)
    stats = load_statistics(root)
    travel = load_travel(root)
    graph = load_adjacency(root)
    valid = validate_assignments(ms, hs, records)
    current_ms, current_hs = current_maps(records)
    moved_ms = sorted(key for key in ms if ms[key] != current_ms[key])
    moved_hs = sorted(key for key in hs if hs[key] != current_hs[key])
    moved_students = sum(
        _number(row.get("hs_2324")) or 0
        for row in records
        if str(int(row["polygon_id"])) in set(moved_hs)
    )
    school_2324 = {
        "MS": _school_metrics(records, ms, "MS", capacities, "2324"),
        "HS": _school_metrics(records, hs, "HS", capacities, "2324"),
    }
    school_2526 = {
        "MS": _school_metrics(records, ms, "MS", capacities, "2526"),
        "HS": _school_metrics(records, hs, "HS", capacities, "2526"),
    }
    feeders = _feeder_metrics(records, ms, hs)
    proxy = _proxy_metrics(records, hs, travel)
    demographics = {}
    for level, assignments in (("MS", ms), ("HS", hs)):
        prefix = level.lower()
        demographics[level] = {
            "dc": _weighted_statistics(records, assignments, level, stats, f"{prefix}_dcert_p"),
            "math": _weighted_statistics(records, assignments, level, stats, f"{prefix}_mth_met"),
            "ela": _weighted_statistics(records, assignments, level, stats, f"{prefix}_ela_met"),
        }
    hs_util = [
        value["utilization"]
        for value in school_2324["HS"].values()
        if value["utilization"] is not None
    ]
    ms_util = [
        value["utilization"]
        for value in school_2324["MS"].values()
        if value["utilization"] is not None
    ]
    reported = {
        "hs13_2324_available_enrollment": school_2324["HS"].get("High School 13", {}).get("available_enrollment"),
        "hs13_2324_utilization": school_2324["HS"].get("High School 13", {}).get("utilization"),
        "hs13_2526_utilization": school_2526["HS"].get("High School 13", {}).get("utilization"),
        "max_hs_utilization_2324": max(hs_util, default=None),
        "hs_over_110_count_2324": sum(value > 1.10 for value in hs_util),
        "ms_over_110_count_2324": sum(value > 1.10 for value in ms_util),
        "low_feed_count_2324": feeders["low_feed_count"],
        "average_proxy_minutes_2324": proxy["weighted_average_minutes"],
        "moved_hs_polygon_count": len(moved_hs),
        "moved_ms_polygon_count": len(moved_ms),
        "moved_hs_available_students_2324": round(moved_students, 6),
    }
    hs13 = "High School 13"
    for label in ("dc", "math", "ela"):
        reported[f"hs13_2324_{label if label != 'dc' else 'dcert'}_weighted_pct"] = (
            demographics["HS"][label].get(hs13, {}).get("weighted_pct")
        )
    return {
        "valid": valid,
        "reported_metrics": reported,
        "school_metrics_2324": school_2324,
        "school_metrics_2526": school_2526,
        "feeders": feeders,
        "components": {"MS": _component_counts(ms, graph), "HS": _component_counts(hs, graph)},
        "moved_polygons": {"MS": moved_ms, "HS": moved_hs},
        "proxy": proxy,
        "demographics": demographics,
    }


def apply_edits(base_ms, base_hs, edits):
    ms, hs = dict(base_ms), dict(base_hs)
    seen = set()
    for edit in edits:
        level = edit.get("school_level")
        key = str(edit.get("polygon_id"))
        pair = (level, key)
        if pair in seen:
            raise ValueError(f"duplicate assignment edit: {pair}")
        seen.add(pair)
        target = ms if level == "MS" else hs if level == "HS" else None
        if target is None or key not in target:
            raise ValueError(f"invalid assignment edit: {edit}")
        if target[key] != edit.get("from_school"):
            raise ValueError(f"from_school does not match base assignment: {edit}")
        target[key] = edit.get("to_school")
    return ms, hs
