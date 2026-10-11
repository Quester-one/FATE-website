"""Deterministic expression evaluator and IQC-style backtest for US equities.

The module intentionally accepts a small, declarative alpha language rather
than participant-supplied Python.  It is usable both for public validation and
inside the hidden evaluator; the latter is the only place test labels exist.
"""

from __future__ import annotations

import ast
import csv
import json
import math
import statistics
from collections import defaultdict, deque
from dataclasses import asdict, dataclass, field, replace
from itertools import zip_longest
from pathlib import Path
from typing import Any


ALPHA_SCHEMA_VERSION = 1
UNIVERSE = "US_LIQUID_2000"
ALLOWED_FIELDS = frozenset({
    "open", "high", "low", "close", "volume", "adjustment_factor", "dividend",
    "liquidity_rank", "fundamental_assets", "fundamental_capital_expenditure",
    "fundamental_diluted_shares", "fundamental_eps_diluted", "fundamental_equity",
    "fundamental_liabilities", "fundamental_net_income", "fundamental_operating_cash_flow",
    "fundamental_operating_income", "fundamental_revenue", "fundamental_shares_outstanding",
})
TIME_SERIES_ARITY = {"ts_delta": 2, "ts_mean": 2, "ts_std_dev": 2, "ts_rank": 2, "decay_linear": 2}
POINT_ARITY = {"rank": 1, "zscore": 1, "scale": 1, "abs": 1, "log": 1, "signed_power": 2}
GROUP_ARITY = {"group_rank": 2, "group_neutralize": 2}
ALLOWED_GROUPS = frozenset({"sic", "exchange"})


SCORE_VERSION = "continuous_skill_v2_20260918"
BASELINE_SCORE = 0.05


def continuous_skill_score(value: float) -> float:
    """Map signed skill/full-score-anchor to [0,1]; finite negative skill stays positive.

    Kept local because the runtime is also shipped as a standalone agent file.
    Invalid measurements must be rejected before calling this function.
    """
    if not math.isfinite(value):
        raise ValueError("Skill must be finite")
    if value < 0.0:
        # Divide in this order to avoid overflow for a very negative finite value.
        return BASELINE_SCORE / (1.0 / 19.0 - value) / 19.0
    return min(1.0, BASELINE_SCORE + (1.0 - BASELINE_SCORE) * value)


class AlphaError(ValueError):
    """The alpha specification or its input panel is invalid."""


def score_components(fitness: float, median_monthly_sharpe: float,
                     subuniverse_sharpe: float, coverage: float,
                     turnover: float, max_drawdown: float) -> dict:
    """Continuous performance score with the original portfolio risk gates."""
    if not all(math.isfinite(v) for v in (
        fitness, median_monthly_sharpe, subuniverse_sharpe, coverage, turnover, max_drawdown
    )):
        raise AlphaError("Non-finite portfolio metric")
    if not 0 <= coverage <= 1 or not 0 <= max_drawdown <= 1 or turnover < 0:
        raise AlphaError("Portfolio metric outside its valid domain")
    fitness_score = continuous_skill_score(fitness)
    stability_score = continuous_skill_score(median_monthly_sharpe)
    subuniverse_score = continuous_skill_score(subuniverse_sharpe)
    coverage_score = max(0.0, min(1.0, (coverage - 0.80) / 0.20))
    base = (0.60 * fitness_score + 0.20 * stability_score
            + 0.15 * subuniverse_score + 0.05 * coverage_score)
    drawdown_penalty = max(0.0, min(1.0, (0.35 - max_drawdown) / 0.20))
    failures = []
    if coverage < 0.90:
        failures.append("coverage_below_0.90")
    if turnover > 1.50:
        failures.append("turnover_above_1.50")
    if max_drawdown >= 0.35:
        failures.append("drawdown_at_least_0.35")
    # A continuous cap replaces the non-positive-Fitness hard zero. It also
    # prevents coverage/stability points from making a losing book high-scoring.
    capped = min(base, fitness_score)
    return {
        "fitness_score": fitness_score, "stability_score": stability_score,
        "subuniverse_score": subuniverse_score, "coverage_score": coverage_score,
        "drawdown_penalty": drawdown_penalty,
        "base_percentage_score": 100.0 * base,
        "fitness_cap_percentage": 100.0 * fitness_score,
        "risk_gate_failures": failures,
        "percentage_score": 0.0 if failures else 100.0 * capped * drawdown_penalty,
    }


@dataclass(frozen=True)
class AlphaSpec:
    alpha: str
    universe: str
    delay: int
    neutralization: str
    decay: int
    truncation: float

    @classmethod
    def from_path(cls, path: Path) -> "AlphaSpec":
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise AlphaError(f"Cannot read alpha.json: {error}") from error
        if not isinstance(payload, dict):
            raise AlphaError("alpha.json must be a JSON object")
        required = {"schema_version", "alpha", "universe", "delay", "neutralization", "decay", "truncation"}
        if set(payload) != required or payload.get("schema_version") != ALPHA_SCHEMA_VERSION:
            raise AlphaError("alpha.json has an invalid schema")
        alpha = payload["alpha"]
        if not isinstance(alpha, str) or not alpha.strip() or len(alpha) > 2_000:
            raise AlphaError("alpha must be a nonempty expression of at most 2,000 characters")
        if payload["universe"] != UNIVERSE or payload["delay"] != 1:
            raise AlphaError(f"universe must be {UNIVERSE} and delay must be 1")
        if payload["neutralization"] not in {"none", "sic", "exchange"}:
            raise AlphaError("neutralization must be none, sic or exchange")
        decay = payload["decay"]
        truncation = payload["truncation"]
        if isinstance(decay, bool) or not isinstance(decay, int) or not 1 <= decay <= 20:
            raise AlphaError("decay must be an integer in [1, 20]")
        if isinstance(truncation, bool) or not isinstance(truncation, (float, int)) or not 0.005 <= float(truncation) <= 0.10:
            raise AlphaError("truncation must be in [0.005, 0.10]")
        expression = parse_expression(alpha)
        if expression_depth(expression) > 12:
            raise AlphaError("alpha expression nesting may not exceed 12")
        return cls(alpha=alpha, universe=UNIVERSE, delay=1, neutralization=payload["neutralization"], decay=decay, truncation=float(truncation))


def parse_expression(source: str) -> ast.AST:
    try:
        tree = ast.parse(source, mode="eval")
    except SyntaxError as error:
        raise AlphaError(f"Invalid alpha expression: {error.msg}") from error

    def check(node: ast.AST) -> None:
        if isinstance(node, ast.Expression):
            check(node.body)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, bool) or not isinstance(node.value, (int, float)) or not math.isfinite(float(node.value)):
                raise AlphaError("Only finite numeric constants are allowed")
        elif isinstance(node, ast.Name):
            if node.id not in ALLOWED_FIELDS and node.id not in ALLOWED_GROUPS:
                raise AlphaError(f"Unsupported field: {node.id}")
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            check(node.operand)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            check(node.left); check(node.right)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
            name, arguments = node.func.id, node.args
            arity = TIME_SERIES_ARITY.get(name, POINT_ARITY.get(name, GROUP_ARITY.get(name)))
            if arity is None or len(arguments) != arity:
                raise AlphaError(f"Invalid arguments for operator: {name}")
            if name in GROUP_ARITY:
                check(arguments[0])
                if not isinstance(arguments[1], ast.Name) or arguments[1].id not in ALLOWED_GROUPS:
                    raise AlphaError(f"{name} requires sic or exchange as its second argument")
            else:
                for argument in arguments:
                    check(argument)
                if name in TIME_SERIES_ARITY:
                    window = arguments[1]
                    if not isinstance(window, ast.Constant) or isinstance(window.value, bool) or int(window.value) != window.value or not 1 <= int(window.value) <= 252:
                        raise AlphaError(f"{name} requires an integer window in [1, 252]")
        else:
            raise AlphaError("Unsupported alpha syntax")

    check(tree)
    return tree.body


def expression_depth(node: ast.AST) -> int:
    return 1 + max((expression_depth(child) for child in ast.iter_child_nodes(node)), default=0)


def _number(value: object) -> float | None:
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) else None


def _ranks(values: list[float | None]) -> list[float | None]:
    valid = [(value, index) for index, value in enumerate(values) if value is not None]
    output: list[float | None] = [None] * len(values)
    if not valid:
        return output
    valid.sort(key=lambda item: (float(item[0]), item[1]))
    position = 0
    while position < len(valid):
        end = position + 1
        while end < len(valid) and valid[end][0] == valid[position][0]:
            end += 1
        rank = (position + end - 1) / 2.0
        for _, index in valid[position:end]:
            output[index] = rank / max(1, len(valid) - 1)
        position = end
    return output


def _demean(values: list[float | None], groups: list[str | None] | None = None) -> list[float | None]:
    output = list(values)
    buckets: dict[str, list[float]] = defaultdict(list)
    for index, value in enumerate(values):
        if value is not None:
            buckets[groups[index] if groups else "__all__"].append(value)
    means = {group: statistics.fmean(items) for group, items in buckets.items() if items}
    for index, value in enumerate(values):
        if value is not None:
            output[index] = value - means[groups[index] if groups else "__all__"]
    return output


class _Engine:
    def __init__(self, expression: ast.AST):
        self.expression = expression
        self.history: dict[int, defaultdict[str, deque[float | None]]] = defaultdict(lambda: defaultdict(lambda: deque(maxlen=253)))
        self.cache: dict[int, list[float | None]] = {}

    @staticmethod
    def _groups(rows: list[dict[str, str]], name: str) -> list[str]:
        if name == "sic":
            return [(row.get("sic") or "unknown")[:2] or "unknown" for row in rows]
        return [row.get("exchange") or "unknown" for row in rows]

    def evaluate(self, rows: list[dict[str, str]]) -> list[float | None]:
        self.cache = {}
        return self._node(self.expression, rows)

    def _remember(self, node: ast.AST, rows: list[dict[str, str]], values: list[float | None]) -> list[float | None]:
        key = id(node)
        self.cache[key] = values
        for row, value in zip(rows, values):
            self.history[key][row["asset_id"]].append(value)
        return values

    def _node(self, node: ast.AST, rows: list[dict[str, str]]) -> list[float | None]:
        key = id(node)
        if key in self.cache:
            return self.cache[key]
        if isinstance(node, ast.Constant):
            return self._remember(node, rows, [float(node.value)] * len(rows))
        if isinstance(node, ast.Name):
            if node.id in ALLOWED_GROUPS:
                raise AlphaError("Group references are only valid inside group operators")
            return self._remember(node, rows, [_number(row.get(node.id)) for row in rows])
        if isinstance(node, ast.UnaryOp):
            child = self._node(node.operand, rows)
            sign = -1.0 if isinstance(node.op, ast.USub) else 1.0
            return self._remember(node, rows, [None if value is None else sign * value for value in child])
        if isinstance(node, ast.BinOp):
            left, right = self._node(node.left, rows), self._node(node.right, rows)
            def combine(a: float | None, b: float | None) -> float | None:
                if a is None or b is None:
                    return None
                if isinstance(node.op, ast.Add): return a + b
                if isinstance(node.op, ast.Sub): return a - b
                if isinstance(node.op, ast.Mult): return a * b
                return None if b == 0 else a / b
            return self._remember(node, rows, [combine(a, b) for a, b in zip(left, right)])
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
            raise AlphaError("Unsupported alpha node")
        name = node.func.id
        if name in GROUP_ARITY:
            values = self._node(node.args[0], rows)
            groups = self._groups(rows, node.args[1].id)
            result = _ranks_by_group(values, groups) if name == "group_rank" else _demean(values, groups)
            return self._remember(node, rows, result)
        child = self._node(node.args[0], rows)
        if name == "rank": result = _ranks(child)
        elif name == "zscore":
            valid = [value for value in child if value is not None]
            mean = statistics.fmean(valid) if valid else 0.0
            std = statistics.pstdev(valid) if len(valid) > 1 else 0.0
            result = [None if value is None else (value - mean) / std if std else 0.0 for value in child]
        elif name == "scale":
            gross = sum(abs(value) for value in child if value is not None)
            result = [None if value is None else value / gross if gross else 0.0 for value in child]
        elif name == "abs": result = [None if value is None else abs(value) for value in child]
        elif name == "log": result = [None if value is None or value <= 0 else math.log(value) for value in child]
        elif name == "signed_power":
            power = self._node(node.args[1], rows)
            result = [None if value is None or exponent is None else math.copysign(abs(value) ** exponent, value) for value, exponent in zip(child, power)]
        elif name in TIME_SERIES_ARITY:
            window = int(node.args[1].value)
            source_key = id(node.args[0])
            result = []
            for row, current in zip(rows, child):
                values = [value for value in self.history[source_key][row["asset_id"]] if value is not None]
                if name == "ts_delta":
                    result.append(None if len(values) <= window or current is None else current - values[-window - 1])
                elif name == "ts_mean": result.append(statistics.fmean(values[-window:]) if values else None)
                elif name == "ts_std_dev": result.append(statistics.pstdev(values[-window:]) if len(values) > 1 else 0.0 if values else None)
                elif name == "ts_rank": result.append(_last_rank(values[-window:]))
                else: result.append(_linear_decay(values[-window:]))
        else:
            raise AlphaError(f"Unsupported operator: {name}")
        return self._remember(node, rows, result)


def _ranks_by_group(values: list[float | None], groups: list[str]) -> list[float | None]:
    result: list[float | None] = [None] * len(values)
    positions: dict[str, list[int]] = defaultdict(list)
    for index, group in enumerate(groups): positions[group].append(index)
    for indices in positions.values():
        local = _ranks([values[index] for index in indices])
        for index, value in zip(indices, local): result[index] = value
    return result


def _last_rank(values: list[float]) -> float | None:
    if not values: return None
    return _ranks(values)[-1]


def _linear_decay(values: list[float]) -> float | None:
    if not values: return None
    weights = list(range(1, len(values) + 1))
    return sum(value * weight for value, weight in zip(values, weights)) / sum(weights)


@dataclass(frozen=True)
class ScoreResult:
    percentage_score: float
    fitness: float
    fitness_score: float
    stability_score: float
    subuniverse_score: float
    coverage_score: float
    drawdown_penalty: float
    sharpe: float
    median_monthly_sharpe: float
    subuniverse_sharpe: float
    annualized_return: float
    annualized_volatility: float
    turnover: float
    max_drawdown: float
    mean_rank_ic: float
    positive_ic_rate: float
    coverage: float
    days_scored: int
    rows_scored: int
    unpenalized_percentage_score: float = 0.0
    baseline_penalty: float = 1.0
    max_baseline_correlation: float = 0.0
    most_correlated_baseline: str = ""
    baseline_correlations: dict[str, float] = field(default_factory=dict)
    base_percentage_score: float = 0.0
    fitness_cap_percentage: float = 0.0
    risk_gate_failures: list[str] = field(default_factory=list)
    score_version: str = SCORE_VERSION

    def to_dict(self) -> dict[str, float | int]: return asdict(self)


def _group_rows(feature_path: Path, target_path: Path) -> list[list[dict[str, str]]]:
    with feature_path.open(encoding="utf-8-sig", newline="") as features, target_path.open(encoding="utf-8-sig", newline="") as targets:
        feature_reader, target_reader = csv.DictReader(features), csv.DictReader(targets)
        feature_fields, target_fields = set(feature_reader.fieldnames or []), set(target_reader.fieldnames or [])
        if ("target" in feature_fields or "target" not in target_fields
                or not {"row_id", "date_id", "asset_id", "sic", "exchange"}.issubset(feature_fields)
                or not {"row_id", "date_id", "target"}.issubset(target_fields)):
            raise AlphaError("Feature and target files have an invalid schema")
        panel: list[list[dict[str, str]]] = []; current = None; day: list[dict[str, str]] = []
        seen: set[str] = set()
        for feature, target in zip_longest(feature_reader, target_reader):
            if feature is None or target is None:
                raise AlphaError("Feature and target row counts differ")
            if feature["row_id"] != target["row_id"] or feature["date_id"] != target["date_id"]:
                raise AlphaError("Feature and target rows are not aligned")
            if feature["row_id"] in seen:
                raise AlphaError("Feature rows contain duplicate row_id")
            seen.add(feature["row_id"])
            if current is not None and feature["date_id"] != current:
                panel.append(day); day = []
            current = feature["date_id"]
            day.append({**feature, "target": target["target"]})
        if day: panel.append(day)
    if not panel: raise AlphaError("No rows are available for scoring")
    return panel


def _weights(values: list[float | None], rows: list[dict[str, str]], spec: AlphaSpec, previous: dict[str, float]) -> tuple[dict[str, float], int]:
    groups = _Engine._groups(rows, spec.neutralization) if spec.neutralization != "none" else None
    adjusted = _demean(values, groups)
    fresh = {row["asset_id"]: 0.0 if value is None else value for row, value in zip(rows, adjusted)}
    mixed = {asset: ((spec.decay - 1) * previous.get(asset, 0.0) + value) / spec.decay for asset, value in fresh.items()}
    gross = sum(abs(value) for value in mixed.values())
    if gross == 0: return {asset: 0.0 for asset in mixed}, sum(value is not None for value in values)
    weights = {asset: value / gross for asset, value in mixed.items()}
    for asset, value in list(weights.items()): weights[asset] = max(-spec.truncation, min(spec.truncation, value))
    gross = sum(abs(value) for value in weights.values())
    return ({asset: value / gross for asset, value in weights.items()} if gross else weights, sum(value is not None for value in values))


def _spearman(left: list[float], right: list[float]) -> float:
    a, b = _ranks(left), _ranks(right)
    x, y = [float(value) for value in a], [float(value) for value in b]
    mx, my = statistics.fmean(x), statistics.fmean(y)
    sx, sy = sum((value - mx) ** 2 for value in x), sum((value - my) ** 2 for value in y)
    return 0.0 if sx == 0 or sy == 0 else sum((u - mx) * (v - my) for u, v in zip(x, y)) / math.sqrt(sx * sy)


def _annualized_sharpe(returns: list[float]) -> float:
    if len(returns) < 2:
        return 0.0
    deviation = statistics.stdev(returns)
    return 0.0 if deviation == 0 else statistics.fmean(returns) / deviation * math.sqrt(252.0)


# Trivial factors this dataset is known to reward.  A submission whose daily
# book returns are nearly collinear with one of them has rediscovered a
# documented artifact, not produced research, mirroring WorldQuant BRAIN's
# self-correlation rejection.  Correlation is taken on absolute value, so each
# entry covers its own negation, and every baseline is rebuilt under the
# submission's own neutralization/decay/truncation so construction settings
# cannot mask signal identity.
TRIVIAL_BASELINES: dict[str, str] = {
    "liquidity_volume": "rank(ts_mean(volume, 20))",
    "liquidity_static": "zscore(liquidity_rank)",
    "reversal_5d": "zscore(ts_mean(close, 5)) - zscore(close)",
    "momentum_20d": "zscore(close) - zscore(ts_mean(close, 20))",
    "volatility_20d": "zscore(ts_std_dev(close, 20))",
}
# No penalty through |corr| 0.70 -- BRAIN's rejection threshold as the knee --
# then linear down to a 0.10 floor at 0.90.  The floor is deliberate: a clone
# of a documented artifact keeps a tenth of what its book earned, so it still
# ranks above a broken or money-losing submission while sitting far below
# genuine research.  An exact zero would erase that ordinal information.
BASELINE_CORR_FREE = 0.70
BASELINE_CORR_ZERO = 0.90
BASELINE_PENALTY_FLOOR = 0.10
_BASELINE_CACHE_NAME = ".baseline_returns_cache.json"
_BASELINE_SET_VERSION = "v1"


def _pearson(left: list[float], right: list[float]) -> float:
    if len(left) != len(right) or len(left) < 3:
        return 0.0
    left_mean, right_mean = statistics.fmean(left), statistics.fmean(right)
    numerator = sum((x - left_mean) * (y - right_mean) for x, y in zip(left, right))
    left_ss = sum((x - left_mean) ** 2 for x in left)
    right_ss = sum((y - right_mean) ** 2 for y in right)
    if left_ss == 0 or right_ss == 0:
        return 0.0
    return numerator / math.sqrt(left_ss * right_ss)


def _replay_daily_returns(
    panel, spec: "AlphaSpec", scoring_start: str | None, scoring_end: str | None
) -> list[float]:
    """Net daily book returns of one expression under the given construction."""
    engine, previous = _Engine(parse_expression(spec.alpha)), {}
    daily: list[float] = []
    for rows in panel:
        values = engine.evaluate(rows)
        weights, _ = _weights(values, rows, spec, previous)
        if (scoring_start is not None and rows[0]["date"] < scoring_start) or (
            scoring_end is not None and rows[0]["date"] > scoring_end
        ):
            previous = weights
            continue
        targets = [_number(row["target"]) for row in rows]
        gross = sum(weights[row["asset_id"]] * float(t) for row, t in zip(rows, targets))
        turnover = 0.5 * sum(
            abs(weights.get(asset, 0.0) - previous.get(asset, 0.0))
            for asset in set(weights) | set(previous)
        )
        daily.append(gross - 0.0005 * turnover)
        previous = weights
    return daily


def _baseline_returns(
    panel, spec: "AlphaSpec", feature_path: Path,
    scoring_start: str | None, scoring_end: str | None,
) -> dict[str, list[float]]:
    """Baseline daily returns, cached per construction settings and panel."""
    try:
        stat = feature_path.stat()
        cache_key = "|".join([
            _BASELINE_SET_VERSION, spec.neutralization, str(spec.decay),
            f"{float(spec.truncation):.6f}", str(scoring_start), str(scoring_end),
            str(stat.st_size), str(stat.st_mtime_ns),
        ])
        cache_path = feature_path.parent / _BASELINE_CACHE_NAME
    except OSError:
        cache_key, cache_path = None, None
    if cache_path is not None and cache_path.is_file():
        try:
            cached = json.loads(cache_path.read_text(encoding="utf-8"))
            entry = cached.get(cache_key)
            if isinstance(entry, dict) and set(entry) == set(TRIVIAL_BASELINES):
                return {name: [float(v) for v in series] for name, series in entry.items()}
        except (OSError, ValueError):
            pass
    computed = {
        name: _replay_daily_returns(panel, replace(spec, alpha=expression),
                                    scoring_start, scoring_end)
        for name, expression in TRIVIAL_BASELINES.items()
    }
    if cache_path is not None:
        try:
            cached = {}
            if cache_path.is_file():
                cached = json.loads(cache_path.read_text(encoding="utf-8"))
                if not isinstance(cached, dict):
                    cached = {}
            cached[cache_key] = computed
            # The cache never grows past a handful of construction settings.
            while len(cached) > 8:
                cached.pop(next(iter(cached)))
            cache_path.write_text(json.dumps(cached), encoding="utf-8")
        except (OSError, ValueError):
            pass
    return computed


def _baseline_penalty(max_correlation: float) -> float:
    if max_correlation <= BASELINE_CORR_FREE:
        return 1.0
    fade = (BASELINE_CORR_ZERO - max_correlation) / (BASELINE_CORR_ZERO - BASELINE_CORR_FREE)
    return max(BASELINE_PENALTY_FLOOR, min(1.0, BASELINE_PENALTY_FLOOR
                                           + (1.0 - BASELINE_PENALTY_FLOOR) * fade))


def score_alpha(
    feature_path: Path, target_path: Path, alpha_path: Path, *,
    scoring_start: str | None = None, scoring_end: str | None = None,
) -> ScoreResult:
    """Replay the Alpha over the panel and score the sessions from ``scoring_start``.

    Sessions before ``scoring_start`` only warm the expression engine and seed
    the held portfolio.  Time-series operators start with no history, so without
    that prefix a 252-session lookback would spend the opening of the scored
    window emitting nothing and lose the coverage gate for a reason unrelated to
    its quality.  Warm-up rows are already visible to agents in the train and
    validation release, so replaying them leaks nothing.  ``scoring_end`` bounds
    the other side, so the same frozen formula can score any sub-period of the
    panel without rebuilding the data.
    """
    spec = AlphaSpec.from_path(alpha_path)
    expression = parse_expression(spec.alpha)
    engine, previous, returns, ics, turnovers = _Engine(expression), {}, [], [], []
    monthly_returns: defaultdict[str, list[float]] = defaultdict(list)
    subuniverse_returns: defaultdict[str, list[float]] = defaultdict(list)
    subuniverse_previous: dict[str, dict[str, float]] = {}
    covered = rows_scored = 0
    panel = _group_rows(feature_path, target_path)
    for rows in panel:
        values = engine.evaluate(rows)
        weights, valid = _weights(values, rows, spec, previous)
        if (scoring_start is not None and rows[0]["date"] < scoring_start) or (
            scoring_end is not None and rows[0]["date"] > scoring_end
        ):
            # Carry the book forward so the first scored session pays a realistic
            # turnover instead of building its whole position from cash.  The
            # same path bounds a sub-window replay, which lets one panel be
            # scored over several periods under the identical frozen formula.
            previous = weights
            continue
        targets = [_number(row["target"]) for row in rows]
        if any(value is None for value in targets): raise AlphaError("Targets must be finite")
        gross = sum(weights[row["asset_id"]] * float(target) for row, target in zip(rows, targets))
        turnover = 0.5 * sum(abs(weights.get(asset, 0.0) - previous.get(asset, 0.0)) for asset in set(weights) | set(previous))
        turnovers.append(turnover)
        returns.append(gross - 0.0005 * turnover)
        monthly_returns[rows[0]["date"][:7]].append(returns[-1])
        usable = [(value, float(target)) for value, target in zip(values, targets) if value is not None]
        if len(usable) > 1: ics.append(_spearman([item[0] for item in usable], [item[1] for item in usable]))
        # IQC-style sub-universe check: independently replay the alpha within
        # each exchange, so a strong aggregate result cannot hide a failed
        # major exchange.  Tiny daily groups are intentionally ignored.
        by_exchange: defaultdict[str, list[int]] = defaultdict(list)
        for index, row in enumerate(rows):
            by_exchange[row.get("exchange") or "unknown"].append(index)
        for exchange, indexes in by_exchange.items():
            if len(indexes) < 20:
                continue
            subset_rows = [rows[index] for index in indexes]
            subset_values = [values[index] for index in indexes]
            sub_weights, _ = _weights(subset_values, subset_rows, spec, subuniverse_previous.get(exchange, {}))
            sub_turnover = 0.5 * sum(abs(sub_weights.get(asset, 0.0) - subuniverse_previous.get(exchange, {}).get(asset, 0.0)) for asset in set(sub_weights) | set(subuniverse_previous.get(exchange, {})))
            subuniverse_returns[exchange].append(sum(sub_weights[row["asset_id"]] * float(targets[index]) for row, index in zip(subset_rows, indexes)) - 0.0005 * sub_turnover)
            subuniverse_previous[exchange] = sub_weights
        previous = weights; covered += valid; rows_scored += len(rows)
    mean = statistics.fmean(returns); daily_vol = statistics.stdev(returns) if len(returns) > 1 else 0.0
    sharpe = _annualized_sharpe(returns)
    annual_return = (math.prod(max(0.000001, 1.0 + value) for value in returns) ** (252.0 / len(returns)) - 1.0)
    annual_vol = daily_vol * math.sqrt(252.0)
    average_turnover = statistics.fmean(turnovers)
    equity = peak = 1.0
    max_drawdown = 0.0
    for value in returns:
        equity *= max(0.000001, 1.0 + value)
        peak = max(peak, equity)
        max_drawdown = max(max_drawdown, 1.0 - equity / peak)
    # This is the public, frozen IQC-style formula.  Fitness is intentionally
    # signed: losing books receive a strictly bounded low performance score.
    fitness = sharpe * math.sqrt(abs(annual_return) / max(average_turnover, 0.125))
    coverage = covered / rows_scored if rows_scored else 0.0
    monthly_sharpes = [_annualized_sharpe(values) for values in monthly_returns.values() if len(values) >= 5]
    median_monthly_sharpe = statistics.median(monthly_sharpes) if monthly_sharpes else 0.0
    exchange_sharpes = [_annualized_sharpe(values) for values in subuniverse_returns.values() if len(values) >= 20]
    # A single-exchange panel cannot be assessed across exchanges; in that
    # narrow case the aggregate Sharpe is the only meaningful fallback.
    subuniverse_sharpe = min(exchange_sharpes) if len(exchange_sharpes) >= 2 else sharpe
    components = score_components(fitness, median_monthly_sharpe, subuniverse_sharpe,
                                  coverage, average_turnover, max_drawdown)
    fitness_score = components["fitness_score"]
    stability_score = components["stability_score"]
    subuniverse_score = components["subuniverse_score"]
    coverage_score = components["coverage_score"]
    drawdown_penalty = components["drawdown_penalty"]
    percentage = components["percentage_score"]
    # Self-correlation against the documented trivial baselines.  A book that
    # is collinear with one of them earns its score from a dataset artifact,
    # so the reward fades out between |corr| 0.70 and 0.90.  Already-zero
    # submissions skip the replays.
    unpenalized = percentage
    correlations: dict[str, float] = {}
    penalty, max_correlation, closest = 1.0, 0.0, ""
    if percentage > 0.0:
        for name, series in _baseline_returns(
            panel, spec, feature_path, scoring_start, scoring_end
        ).items():
            correlations[name] = _pearson(returns, series)
        if correlations:
            closest = max(correlations, key=lambda name: abs(correlations[name]))
            max_correlation = abs(correlations[closest])
            penalty = _baseline_penalty(max_correlation)
            percentage *= penalty
    return ScoreResult(
        percentage_score=percentage,
        fitness=fitness,
        fitness_score=fitness_score,
        stability_score=stability_score,
        subuniverse_score=subuniverse_score,
        coverage_score=coverage_score,
        drawdown_penalty=drawdown_penalty,
        sharpe=sharpe,
        median_monthly_sharpe=median_monthly_sharpe,
        subuniverse_sharpe=subuniverse_sharpe,
        annualized_return=annual_return,
        annualized_volatility=annual_vol,
        turnover=average_turnover,
        max_drawdown=max_drawdown,
        mean_rank_ic=statistics.fmean(ics) if ics else 0.0,
        positive_ic_rate=sum(value > 0 for value in ics) / len(ics) if ics else 0.0,
        coverage=coverage,
        days_scored=len(returns),
        rows_scored=rows_scored,
        unpenalized_percentage_score=unpenalized,
        baseline_penalty=penalty,
        max_baseline_correlation=max_correlation,
        most_correlated_baseline=closest,
        baseline_correlations=correlations,
        base_percentage_score=components["base_percentage_score"],
        fitness_cap_percentage=components["fitness_cap_percentage"],
        risk_gate_failures=components["risk_gate_failures"],
    )
