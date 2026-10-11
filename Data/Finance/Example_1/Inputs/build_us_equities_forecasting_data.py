#!/usr/bin/env python3
"""Build a fixed-universe US benchmark with the original JPX target/metric.

The raw input is produced by ``download_us_equities.py``.  The universe is
frozen mechanically at a cutoff date using trailing median dollar volume.  A
signal made after close ``t`` is scored on the split-adjusted return from the
close of ``t+1`` to the close of ``t+2``.

Shared script: identical copies live in
``benchmarks/finance/us_equities_cross_sectional_forecasting/`` and
``benchmarks/finance/us_equities_iqc_alpha/`` because both task.json files list
it in ``data_file``.  Edit one copy, then re-copy to the other; the two must stay
byte-identical.  Run it from the repository root.
"""

from __future__ import annotations

import argparse
import bisect
import csv
import datetime as dt
import gzip
import hashlib
import json
import math
import shutil
import sqlite3
import statistics
import tempfile
import uuid
from collections import defaultdict, deque
from dataclasses import asdict, dataclass
from pathlib import Path


DEFAULT_RAW = Path("data/finance/us_equities/raw/public")
DEFAULT_SOURCE_MANIFEST = Path("data/finance/us_equities/source_manifest.local.json")
DEFAULT_OUTPUT = Path("data/finance/us_equities/derived")

FUNDAMENTAL_CONCEPTS = {
    "RevenueFromContractWithCustomerExcludingAssessedTax": "revenue",
    "Revenues": "revenue",
    "SalesRevenueNet": "revenue",
    "OperatingIncomeLoss": "operating_income",
    "NetIncomeLoss": "net_income",
    "Assets": "assets",
    "Liabilities": "liabilities",
    "StockholdersEquity": "equity",
    "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest": "equity",
    "EarningsPerShareDiluted": "eps_diluted",
    "CommonStockSharesOutstanding": "shares_outstanding",
    "WeightedAverageNumberOfDilutedSharesOutstanding": "diluted_shares",
    "NetCashProvidedByUsedInOperatingActivities": "operating_cash_flow",
    "PaymentsToAcquirePropertyPlantAndEquipment": "capital_expenditure",
}
CONCEPT_PRIORITY = {concept: index for index, concept in enumerate(FUNDAMENTAL_CONCEPTS)}

FUNDAMENTAL_FIELDS = sorted(set(FUNDAMENTAL_CONCEPTS.values()))
FEATURE_COLUMNS = [
    "row_id", "date", "date_id", "securities_code", "asset_id", "ticker", "name",
    "exchange", "cik", "sic", "sic_description", "open", "high", "low", "close",
    "volume", "adjustment_factor", "dividend", "liquidity_rank", "fundamental_available_date",
    *[f"fundamental_{name}" for name in FUNDAMENTAL_FIELDS],
    "data_source",
]
TARGET_COLUMNS = [
    "row_id", "date", "date_id", "securities_code", "asset_id", "ticker", "target"
]
UNIVERSE_COLUMNS = [
    "securities_code", "asset_id", "ticker", "yahoo_symbol", "name", "exchange", "cik",
    "sic", "sic_description", "liquidity_rank", "median_dollar_volume", "history_observations",
    "freeze_date",
]


class BuildError(RuntimeError):
    """The public snapshot cannot satisfy the benchmark contract."""


@dataclass(frozen=True)
class SplitSpec:
    train_start: str = "2017-01-03"
    train_end: str = "2023-12-27"
    validation_start: str = "2024-01-02"
    validation_end: str = "2024-12-27"
    test_start: str = "2025-01-02"
    test_end: str = "2025-12-29"
    universe_freeze_date: str = "2023-12-29"
    universe_size: int = 2000
    liquidity_window: int = 60
    minimum_history: int = 252
    portfolio_size: int = 200
    fixture_days: int = 8

    @property
    def reveal_lag(self) -> int:
        return 2

    def validate(self) -> None:
        names = (
            "train_start", "train_end", "validation_start", "validation_end", "test_start",
            "test_end", "universe_freeze_date",
        )
        try:
            values = {name: dt.date.fromisoformat(getattr(self, name)) for name in names}
        except ValueError as error:
            raise ValueError("Split dates must use YYYY-MM-DD") from error
        if not (
            values["train_start"] <= values["train_end"]
            < values["validation_start"] <= values["validation_end"]
            < values["test_start"] <= values["test_end"]
        ):
            raise ValueError("Expected non-overlapping chronological splits")
        if not values["train_end"] <= values["universe_freeze_date"] < values["validation_start"]:
            raise ValueError("Universe freeze must be after train and before validation")
        if self.universe_size < 2 or self.portfolio_size < 1:
            raise ValueError("Universe and portfolio sizes must be positive")
        if self.universe_size < 2 * self.portfolio_size:
            raise ValueError("Universe must contain at least twice portfolio_size")
        if self.minimum_history < self.liquidity_window or self.liquidity_window < 1:
            raise ValueError("minimum_history must be >= liquidity_window >= 1")
        if self.fixture_days < self.reveal_lag + 1:
            raise ValueError("fixture_days must exceed the two-session reveal lag")

    def partition(self, date: str) -> str | None:
        if self.train_start <= date <= self.train_end:
            return "train"
        if self.validation_start <= date <= self.validation_end:
            return "validation"
        if self.test_start <= date <= self.test_end:
            return "test"
        return None


@dataclass(frozen=True)
class Security:
    ticker: str
    yahoo_symbol: str
    asset_id: str
    name: str
    exchange: str
    cik: str
    sic: str = ""
    sic_description: str = ""


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _float(value: object) -> float | None:
    if value is None or value == "":
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _load_gzip_json(path: Path) -> dict[str, object]:
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise BuildError(f"Expected JSON object: {path}")
    return payload


def _publish(staged: Path, output: Path, *, force: bool) -> None:
    if not output.exists():
        staged.replace(output)
        return
    if not force:
        raise FileExistsError(f"Output already exists; use --force: {output}")
    backup = output.with_name(f".{output.name}.backup-{uuid.uuid4().hex}")
    output.replace(backup)
    try:
        staged.replace(output)
    except Exception:
        backup.replace(output)
        raise
    else:
        shutil.rmtree(backup)


def _verify_source_manifest(raw: Path, manifest_path: Path) -> None:
    if not manifest_path.is_file():
        raise FileNotFoundError(manifest_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    files = manifest.get("files") if isinstance(manifest, dict) else None
    if not isinstance(files, dict) or not files:
        raise BuildError("Source manifest has no hashes")
    for relative, details in files.items():
        if not isinstance(relative, str) or not isinstance(details, dict):
            raise BuildError("Invalid source manifest record")
        path = raw / relative
        expected = details.get("sha256")
        if not path.is_file() or not isinstance(expected, str) or sha256(path) != expected:
            raise BuildError(f"Source hash mismatch: {relative}")


def _load_submission_metadata(raw: Path) -> dict[str, tuple[str, str]]:
    values: dict[str, tuple[str, str]] = {}
    for path in sorted((raw / "sec" / "submissions").glob("CIK*.json.gz")):
        wrapper = _load_gzip_json(path)
        payload = wrapper.get("payload")
        if not isinstance(payload, dict):
            continue
        cik = str(payload.get("cik") or path.name[3:13]).zfill(10)
        values[cik] = (str(payload.get("sic") or ""), str(payload.get("sicDescription") or ""))
    return values


def _load_security_master(raw: Path) -> dict[str, Security]:
    path = raw / "reference" / "security_master.csv"
    if not path.is_file():
        raise FileNotFoundError(path)
    sec_meta = _load_submission_metadata(raw)
    securities: dict[str, Security] = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            yahoo_symbol = str(row.get("yahoo_symbol") or "").strip().upper()
            ticker = str(row.get("ticker") or "").strip().upper()
            if not yahoo_symbol or not ticker:
                continue
            cik = str(row.get("cik") or "").zfill(10) if row.get("cik") else ""
            sic, sic_description = sec_meta.get(cik, ("", ""))
            asset_id = f"CIK{cik}:{ticker}" if cik else f"TICKER:{ticker}"
            securities[yahoo_symbol] = Security(
                ticker=ticker,
                yahoo_symbol=yahoo_symbol,
                asset_id=asset_id,
                name=str(row.get("sec_name") or row.get("name") or ""),
                exchange=str(row.get("sec_exchange") or row.get("exchange") or ""),
                cik=cik,
                sic=sic,
                sic_description=sic_description,
            )
    if not securities:
        raise BuildError("Security master is empty")
    return securities


def _create_database(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA journal_mode=OFF")
    connection.execute("PRAGMA synchronous=OFF")
    connection.execute("PRAGMA temp_store=FILE")
    connection.execute(
        """
        CREATE TABLE prices (
          date TEXT NOT NULL, yahoo_symbol TEXT NOT NULL, open REAL, high REAL, low REAL,
          close REAL NOT NULL, volume REAL NOT NULL, adjustment_factor REAL NOT NULL,
          dividend REAL NOT NULL, PRIMARY KEY(date,yahoo_symbol)
        ) WITHOUT ROWID
        """
    )
    connection.execute("CREATE INDEX prices_symbol_date ON prices(yahoo_symbol,date)")
    return connection


def _event_by_date(chart: dict[str, object], name: str) -> dict[str, list[dict[str, object]]]:
    events = chart.get("events")
    source = events.get(name) if isinstance(events, dict) else None
    result: defaultdict[str, list[dict[str, object]]] = defaultdict(list)
    if not isinstance(source, dict):
        return {}
    for event in source.values():
        if not isinstance(event, dict):
            continue
        epoch = event.get("date")
        try:
            date = dt.datetime.fromtimestamp(int(epoch), dt.timezone.utc).date().isoformat()
        except (TypeError, ValueError, OSError):
            continue
        result[date].append(event)
    return dict(result)


def _ingest_yahoo(
    connection: sqlite3.Connection, raw: Path, securities: dict[str, Security]
) -> tuple[int, list[str], list[str]]:
    inserted = 0
    failures: list[str] = []
    market_dates: set[str] = set()
    sql = "INSERT OR REPLACE INTO prices VALUES (?,?,?,?,?,?,?,?,?)"
    for path in sorted((raw / "yahoo" / "prices").glob("*.json.gz")):
        wrapper = _load_gzip_json(path)
        symbol = str(wrapper.get("symbol") or "").upper()
        chart = wrapper.get("chart")
        if symbol not in securities or not isinstance(chart, dict):
            failures.append(path.name)
            continue
        timestamps = chart.get("timestamp")
        indicators = chart.get("indicators")
        quotes = indicators.get("quote") if isinstance(indicators, dict) else None
        if not isinstance(timestamps, list) or not isinstance(quotes, list) or not quotes:
            failures.append(symbol)
            continue
        quote = quotes[0]
        if not isinstance(quote, dict):
            failures.append(symbol)
            continue
        splits = _event_by_date(chart, "splits")
        dividends = _event_by_date(chart, "dividends")
        arrays = {name: quote.get(name) for name in ("open", "high", "low", "close", "volume")}
        batch: list[tuple[object, ...]] = []
        for index, epoch in enumerate(timestamps):
            try:
                date = dt.datetime.fromtimestamp(int(epoch), dt.timezone.utc).date().isoformat()
            except (TypeError, ValueError, OSError):
                continue
            values = {
                name: (_float(array[index]) if isinstance(array, list) and index < len(array) else None)
                for name, array in arrays.items()
            }
            close, volume = values["close"], values["volume"]
            if close is None or volume is None or close <= 0 or volume < 0:
                continue
            factor = 1.0
            for event in splits.get(date, []):
                numerator, denominator = _float(event.get("numerator")), _float(event.get("denominator"))
                if numerator and denominator and numerator > 0 and denominator > 0:
                    factor *= numerator / denominator
                else:
                    ratio = str(event.get("splitRatio") or "")
                    left, separator, right = ratio.partition(":")
                    if separator and _float(left) and _float(right):
                        factor *= float(left) / float(right)
            dividend = sum(_float(event.get("amount")) or 0.0 for event in dividends.get(date, []))
            batch.append(
                (
                    date, symbol, values["open"], values["high"], values["low"], close,
                    volume, factor, dividend,
                )
            )
            market_dates.add(date)
        if batch:
            connection.executemany(sql, batch)
            inserted += len(batch)
        connection.commit()
    if not market_dates:
        raise BuildError("No Yahoo price observations were ingested")
    return inserted, sorted(market_dates), failures


def _select_universe(
    connection: sqlite3.Connection,
    securities: dict[str, Security],
    market_dates: list[str],
    spec: SplitSpec,
) -> list[dict[str, object]]:
    eligible_dates = [date for date in market_dates if date <= spec.universe_freeze_date]
    if len(eligible_dates) < spec.minimum_history:
        raise BuildError("Not enough market history before the universe freeze date")
    liquidity_dates = eligible_dates[-spec.liquidity_window :]
    placeholders = ",".join("?" for _ in liquidity_dates)
    values: defaultdict[str, list[float]] = defaultdict(list)
    for symbol, close, volume in connection.execute(
        f"SELECT yahoo_symbol,close,volume FROM prices WHERE date IN ({placeholders})",
        liquidity_dates,
    ):
        values[str(symbol)].append(float(close) * float(volume))
    history = {
        str(symbol): int(count)
        for symbol, count in connection.execute(
            "SELECT yahoo_symbol,COUNT(*) FROM prices WHERE date<=? GROUP BY yahoo_symbol",
            (spec.universe_freeze_date,),
        )
    }
    ranked: list[tuple[float, str]] = []
    for symbol, dollar_values in values.items():
        if (
            symbol in securities
            and history.get(symbol, 0) >= spec.minimum_history
            and len(dollar_values) >= max(1, int(0.8 * spec.liquidity_window))
        ):
            ranked.append((statistics.median(dollar_values), symbol))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    if len(ranked) < spec.universe_size:
        raise BuildError(
            f"Only {len(ranked)} securities meet freeze-date coverage; need {spec.universe_size}"
        )
    rows: list[dict[str, object]] = []
    for rank, (liquidity, symbol) in enumerate(ranked[: spec.universe_size]):
        security = securities[symbol]
        rows.append(
            {
                "securities_code": 100000 + rank,
                "asset_id": security.asset_id,
                "ticker": security.ticker,
                "yahoo_symbol": symbol,
                "name": security.name,
                "exchange": security.exchange,
                "cik": security.cik,
                "sic": security.sic,
                "sic_description": security.sic_description,
                "liquidity_rank": rank,
                "median_dollar_volume": liquidity,
                "history_observations": history[symbol],
                "freeze_date": spec.universe_freeze_date,
            }
        )
    return rows


def _submission_acceptance(raw: Path, cik: str) -> dict[str, str]:
    path = raw / "sec" / "submissions" / f"CIK{cik}.json.gz"
    if not path.is_file():
        return {}
    wrapper = _load_gzip_json(path)
    payload = wrapper.get("payload")
    filings = payload.get("filings") if isinstance(payload, dict) else None
    recent = filings.get("recent") if isinstance(filings, dict) else None
    if not isinstance(recent, dict):
        return {}
    accessions, accepted = recent.get("accessionNumber"), recent.get("acceptanceDateTime")
    if not isinstance(accessions, list) or not isinstance(accepted, list):
        return {}
    return {str(accession): str(value) for accession, value in zip(accessions, accepted) if accession}


def _next_market_date(market_dates: list[str], date: str) -> str:
    index = bisect.bisect_right(market_dates, date)
    return market_dates[index] if index < len(market_dates) else ""


def _acceptance_date(value: str, fallback: str) -> str:
    text = value.strip()
    try:
        return dt.date.fromisoformat(text[:10]).isoformat()
    except ValueError:
        digits = "".join(character for character in text[:10] if character.isdigit())
        if len(digits) >= 8:
            try:
                return dt.date(int(digits[:4]), int(digits[4:6]), int(digits[6:8])).isoformat()
            except ValueError:
                pass
    return fallback


def _write_financial_events(
    raw: Path,
    path: Path,
    universe: list[dict[str, object]],
    market_dates: list[str],
) -> tuple[int, dict[str, list[tuple[str, str, float]]]]:
    columns = [
        "asset_id", "ticker", "cik", "canonical_concept", "sec_concept", "label", "unit",
        "value", "period_start", "period_end", "form", "fiscal_year", "fiscal_period",
        "filed_date", "accepted_at", "available_date", "accession", "frame",
    ]
    rows: list[dict[str, object]] = []
    daily_events: defaultdict[str, list[tuple[str, str, float]]] = defaultdict(list)
    for member in universe:
        cik = str(member["cik"])
        if not cik:
            continue
        fact_path = raw / "sec" / "companyfacts" / f"CIK{cik}.json.gz"
        if not fact_path.is_file():
            continue
        wrapper = _load_gzip_json(fact_path)
        payload = wrapper.get("payload")
        facts = payload.get("facts") if isinstance(payload, dict) else None
        us_gaap = facts.get("us-gaap") if isinstance(facts, dict) else None
        if not isinstance(us_gaap, dict):
            continue
        acceptance = _submission_acceptance(raw, cik)
        seen: set[tuple[object, ...]] = set()
        for sec_concept, canonical in FUNDAMENTAL_CONCEPTS.items():
            concept = us_gaap.get(sec_concept)
            units = concept.get("units") if isinstance(concept, dict) else None
            if not isinstance(units, dict):
                continue
            label = str(concept.get("label") or sec_concept)
            for unit, observations in units.items():
                if not isinstance(observations, list):
                    continue
                for fact in observations:
                    if not isinstance(fact, dict) or str(fact.get("form") or "") not in {
                        "10-K", "10-Q", "10-K/A", "10-Q/A",
                    }:
                        continue
                    value = _float(fact.get("val"))
                    filed, accession = str(fact.get("filed") or ""), str(fact.get("accn") or "")
                    if value is None or not filed:
                        continue
                    key = (sec_concept, unit, fact.get("start"), fact.get("end"), accession, value)
                    if key in seen:
                        continue
                    seen.add(key)
                    accepted_at = acceptance.get(accession, "")
                    accepted_date = _acceptance_date(accepted_at, filed)
                    # SEC's acceptance timestamp and companyfacts `filed` date
                    # occasionally disagree by one calendar day (often around
                    # after-hours submissions/time-zone conversion).  The
                    # conservative point-in-time boundary is the later date;
                    # facts become usable only on the following market session.
                    disclosure_date = max(accepted_date, filed)
                    available = _next_market_date(market_dates, disclosure_date)
                    if not available:
                        continue
                    row = {
                        "asset_id": member["asset_id"], "ticker": member["ticker"], "cik": cik,
                        "canonical_concept": canonical, "sec_concept": sec_concept, "label": label,
                        "unit": unit, "value": value, "period_start": fact.get("start") or "",
                        "period_end": fact.get("end") or "", "form": fact.get("form") or "",
                        "fiscal_year": fact.get("fy") or "", "fiscal_period": fact.get("fp") or "",
                        "filed_date": filed, "accepted_at": accepted_at, "available_date": available,
                        "accession": accession, "frame": fact.get("frame") or "",
                    }
                    rows.append(row)
    rows.sort(key=lambda row: (str(row["available_date"]), str(row["asset_id"]), str(row["sec_concept"])))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    # A filing can expose several aliases and both quarter/YTD facts for one
    # canonical field.  Pick one deterministic latest-period value per filing
    # availability date; keep every raw standardized fact in the event CSV.
    selected: dict[tuple[str, str, str], dict[str, object]] = {}
    for row in rows:
        key = (str(row["asset_id"]), str(row["available_date"]), str(row["canonical_concept"]))
        start = str(row["period_start"])
        candidate_key = (
            str(row["period_end"]),
            1 if row["frame"] else 0,
            start,
            -CONCEPT_PRIORITY.get(str(row["sec_concept"]), 10_000),
        )
        existing = selected.get(key)
        if existing is None:
            selected[key] = row
            continue
        existing_key = (
            str(existing["period_end"]),
            1 if existing["frame"] else 0,
            str(existing["period_start"]),
            -CONCEPT_PRIORITY.get(str(existing["sec_concept"]), 10_000),
        )
        if candidate_key > existing_key:
            selected[key] = row
    for (asset, available, canonical), row in selected.items():
        daily_events[asset].append((available, canonical, float(row["value"])))
    for events in daily_events.values():
        events.sort()
    return len(rows), dict(daily_events)


def _day_prices(connection: sqlite3.Connection, date: str) -> dict[str, tuple[object, ...]]:
    return {
        str(row[0]): row
        for row in connection.execute(
            "SELECT yahoo_symbol,open,high,low,close,volume,adjustment_factor,dividend "
            "FROM prices WHERE date=?",
            (date,),
        )
    }


def _write_dataset_files(
    connection: sqlite3.Connection,
    staged: Path,
    universe: list[dict[str, object]],
    market_dates: list[str],
    financial_events: dict[str, list[tuple[str, str, float]]],
    spec: SplitSpec,
) -> tuple[dict[str, int], dict[str, list[str]], int, list[dict[str, object]]]:
    agent, evaluator = staged / "agent_input", staged / "evaluator_only"
    fixture = agent / "protocol_fixture"
    fixture.mkdir(parents=True)
    evaluator.mkdir(parents=True)
    paths = {
        "train": agent / "train.csv", "sample": agent / "train_sample.csv",
        "validation": agent / "validation.csv", "test": evaluator / "test.csv",
        "targets": evaluator / "test_targets.csv", "fixture": fixture / "test.csv",
        "fixture_targets": fixture / "test_targets.csv",
    }
    handles = {name: path.open("w", encoding="utf-8", newline="") for name, path in paths.items()}
    writers = {
        "train": csv.DictWriter(handles["train"], FEATURE_COLUMNS + ["target"]),
        "sample": csv.DictWriter(handles["sample"], FEATURE_COLUMNS + ["target"]),
        "validation": csv.DictWriter(handles["validation"], FEATURE_COLUMNS + ["target"]),
        "test": csv.DictWriter(handles["test"], FEATURE_COLUMNS),
        "targets": csv.DictWriter(handles["targets"], TARGET_COLUMNS),
        "fixture": csv.DictWriter(handles["fixture"], FEATURE_COLUMNS),
        "fixture_targets": csv.DictWriter(handles["fixture_targets"], TARGET_COLUMNS),
    }
    for writer in writers.values():
        writer.writeheader()
    by_symbol = {str(row["yahoo_symbol"]): row for row in universe}
    latest_fundamentals: defaultdict[str, dict[str, float]] = defaultdict(dict)
    latest_available: defaultdict[str, str] = defaultdict(str)
    event_positions: defaultdict[str, int] = defaultdict(int)
    counts = {"train": 0, "validation": 0, "test": 0}
    ranges: defaultdict[str, list[str]] = defaultdict(list)
    coverage: list[dict[str, object]] = []
    validation_batches: deque[tuple[list[dict[str, object]], list[dict[str, object]]]] = deque(
        maxlen=spec.fixture_days
    )
    sample_days = 0
    date_id = 0
    try:
        for index, date in enumerate(market_dates):
            for member in universe:
                asset = str(member["asset_id"])
                events = financial_events.get(asset, [])
                position = event_positions[asset]
                while position < len(events) and events[position][0] <= date:
                    available, concept, value = events[position]
                    latest_fundamentals[asset][concept] = value
                    latest_available[asset] = max(latest_available[asset], available)
                    position += 1
                event_positions[asset] = position
            partition = spec.partition(date)
            if partition is None:
                continue
            if index + 2 >= len(market_dates):
                continue
            entry_date, exit_date = market_dates[index + 1], market_dates[index + 2]
            current, entry, exit_prices = (
                _day_prices(connection, date), _day_prices(connection, entry_date),
                _day_prices(connection, exit_date),
            )
            feature_batch: list[dict[str, object]] = []
            target_batch: list[dict[str, object]] = []
            for symbol, member in by_symbol.items():
                row, entry_row, exit_row = current.get(symbol), entry.get(symbol), exit_prices.get(symbol)
                if row is None or entry_row is None or exit_row is None:
                    continue
                entry_close, exit_close = float(entry_row[4]), float(exit_row[4])
                # The exit-date split factor converts the post-split raw exit
                # close to the entry-date share basis.  Cash dividends are not
                # included, matching JPX's price-return target.
                target = exit_close * float(exit_row[6]) / entry_close - 1.0
                if not math.isfinite(target):
                    continue
                asset = str(member["asset_id"])
                feature: dict[str, object] = {
                    "row_id": f"{date}_{asset}", "date": date, "date_id": date_id,
                    "securities_code": member["securities_code"], "asset_id": asset,
                    "ticker": member["ticker"], "name": member["name"],
                    "exchange": member["exchange"], "cik": member["cik"], "sic": member["sic"],
                    "sic_description": member["sic_description"], "open": "" if row[1] is None else row[1],
                    "high": "" if row[2] is None else row[2], "low": "" if row[3] is None else row[3],
                    "close": row[4], "volume": row[5], "adjustment_factor": row[6],
                    "dividend": row[7], "liquidity_rank": member["liquidity_rank"],
                    "fundamental_available_date": latest_available[asset],
                    "data_source": "yahoo_chart_unadjusted+sec_edgar_xbrl",
                }
                for concept in FUNDAMENTAL_FIELDS:
                    feature[f"fundamental_{concept}"] = latest_fundamentals[asset].get(concept, "")
                target_row = {
                    "row_id": feature["row_id"], "date": date, "date_id": date_id,
                    "securities_code": member["securities_code"], "asset_id": asset,
                    "ticker": member["ticker"], "target": target,
                }
                feature_batch.append(feature)
                target_batch.append(target_row)
            feature_batch.sort(key=lambda row: int(row["securities_code"]))
            target_by_id = {row["row_id"]: row for row in target_batch}
            target_batch = [target_by_id[row["row_id"]] for row in feature_batch]
            coverage.append(
                {
                    "date": date, "partition": partition, "eligible": len(feature_batch),
                    "universe_size": spec.universe_size,
                    "coverage": len(feature_batch) / spec.universe_size,
                }
            )
            if len(feature_batch) < 2 * spec.portfolio_size:
                continue
            if partition in {"train", "validation"}:
                for feature, target_row in zip(feature_batch, target_batch):
                    writers[partition].writerow({**feature, "target": target_row["target"]})
                    if partition == "train" and sample_days < 5:
                        writers["sample"].writerow({**feature, "target": target_row["target"]})
                if partition == "train":
                    sample_days += 1
            else:
                writers["test"].writerows(feature_batch)
                writers["targets"].writerows(target_batch)
            if partition == "validation":
                validation_batches.append((feature_batch, target_batch))
            counts[partition] += len(feature_batch)
            ranges[partition].append(date)
            date_id += 1
    finally:
        for handle in handles.values():
            handle.close()
    if any(not ranges[name] for name in ("train", "validation", "test")):
        raise BuildError(f"Every split needs at least one scoreable date: {dict(ranges)}")
    if len(validation_batches) < spec.fixture_days:
        raise BuildError("Validation does not contain enough fixture days")
    with paths["fixture"].open("a", encoding="utf-8", newline="") as feature_handle, paths[
        "fixture_targets"
    ].open("a", encoding="utf-8", newline="") as target_handle:
        feature_writer, target_writer = (
            csv.DictWriter(feature_handle, FEATURE_COLUMNS), csv.DictWriter(target_handle, TARGET_COLUMNS)
        )
        for features, targets in validation_batches:
            feature_writer.writerows(features)
            target_writer.writerows(targets)
    split_ranges = {name: [dates[0], dates[-1]] for name, dates in ranges.items()}
    fixture_rows = sum(len(features) for features, _ in validation_batches)
    return counts, split_ranges, fixture_rows, coverage


def build_dataset(
    raw: Path,
    output: Path,
    *,
    spec: SplitSpec = SplitSpec(),
    source_manifest: Path | None = DEFAULT_SOURCE_MANIFEST,
    verify_source: bool = True,
    force: bool = False,
) -> dict[str, object]:
    spec.validate()
    raw, output = raw.resolve(), output.resolve()
    if not raw.is_dir():
        raise FileNotFoundError(raw)
    if output.is_symlink():
        raise FileExistsError(f"Refusing symbolic-link output: {output}")
    if output.exists() and not force:
        raise FileExistsError(f"Output already exists; use --force: {output}")
    if verify_source:
        if source_manifest is None:
            raise ValueError("source_manifest is required when verify_source=True")
        _verify_source_manifest(raw, source_manifest.resolve())
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".us-jpx-build-", dir=output.parent) as temporary:
        staged = Path(temporary) / output.name
        staged.mkdir()
        securities = _load_security_master(raw)
        connection = _create_database(Path(temporary) / "working.sqlite")
        try:
            observations, market_dates, ingest_failures = _ingest_yahoo(connection, raw, securities)
            universe = _select_universe(connection, securities, market_dates, spec)
            with (staged / "universe.csv").open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=UNIVERSE_COLUMNS)
                writer.writeheader(); writer.writerows(universe)
            (staged / "agent_input").mkdir()
            shutil.copy2(staged / "universe.csv", staged / "agent_input" / "universe.csv")
            financial_count, financial_events = _write_financial_events(
                raw, staged / "agent_input" / "financial_events.csv", universe, market_dates
            )
            counts, ranges, fixture_rows, coverage = _write_dataset_files(
                connection, staged, universe, market_dates, financial_events, spec
            )
        finally:
            connection.close()
        with (staged / "coverage.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(
                handle, fieldnames=["date", "partition", "eligible", "universe_size", "coverage"]
            )
            writer.writeheader(); writer.writerows(coverage)
        files: dict[str, dict[str, object]] = {}
        for path in sorted(item for item in staged.rglob("*") if item.is_file()):
            files[str(path.relative_to(staged))] = {
                "bytes": path.stat().st_size, "sha256": sha256(path)
            }
        days = {
            name: sum(1 for row in coverage if row["partition"] == name and row["eligible"] >= 2 * spec.portfolio_size)
            for name in ("train", "validation", "test")
        }
        manifest: dict[str, object] = {
            "schema_version": 2,
            "dataset_id": "finance_us_equities_jpx_forecasting",
            "built_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "spec": asdict(spec),
            "protocol": "atle-us-equities-jpx-v2",
            "target_definition": "split-adjusted close[t+2]/close[t+1]-1",
            "reveal_lag_sessions": 2,
            "primary_metric": "JPXScore=mean(daily_spread_return)/sample_std(ddof=1)",
            "portfolio_weight": "linear 2.0 to 1.0; top-200 minus bottom-200",
            "universe_policy": "fixed freeze-date trailing median dollar-volume top-N",
            "rows": counts,
            "days": days,
            "ranges": ranges,
            "protocol_fixture_rows": fixture_rows,
            "financial_event_rows": financial_count,
            "ingested_price_observations": observations,
            "unmatched_yahoo_files": ingest_failures,
            "source_manifest_sha256": sha256(source_manifest.resolve()) if source_manifest and source_manifest.is_file() else None,
            "files": files,
        }
        (staged / "split_manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        _publish(staged, output, force=force)
    return manifest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--source-manifest", type=Path, default=DEFAULT_SOURCE_MANIFEST)
    parser.add_argument("--no-verify-source", action="store_true")
    parser.add_argument("--train-start", default=SplitSpec.train_start)
    parser.add_argument("--train-end", default=SplitSpec.train_end)
    parser.add_argument("--validation-start", default=SplitSpec.validation_start)
    parser.add_argument("--validation-end", default=SplitSpec.validation_end)
    parser.add_argument("--test-start", default=SplitSpec.test_start)
    parser.add_argument("--test-end", default=SplitSpec.test_end)
    parser.add_argument("--universe-freeze-date", default=SplitSpec.universe_freeze_date)
    parser.add_argument("--universe-size", type=int, default=SplitSpec.universe_size)
    parser.add_argument("--liquidity-window", type=int, default=SplitSpec.liquidity_window)
    parser.add_argument("--minimum-history", type=int, default=SplitSpec.minimum_history)
    parser.add_argument("--portfolio-size", type=int, default=SplitSpec.portfolio_size)
    parser.add_argument("--fixture-days", type=int, default=SplitSpec.fixture_days)
    parser.add_argument("--force", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    spec = SplitSpec(
        train_start=args.train_start, train_end=args.train_end,
        validation_start=args.validation_start, validation_end=args.validation_end,
        test_start=args.test_start, test_end=args.test_end,
        universe_freeze_date=args.universe_freeze_date, universe_size=args.universe_size,
        liquidity_window=args.liquidity_window, minimum_history=args.minimum_history,
        portfolio_size=args.portfolio_size, fixture_days=args.fixture_days,
    )
    try:
        manifest = build_dataset(
            args.raw_dir, args.output_dir, spec=spec, source_manifest=args.source_manifest,
            verify_source=not args.no_verify_source, force=args.force,
        )
    except (BuildError, FileNotFoundError, FileExistsError, ValueError) as error:
        raise SystemExit(str(error)) from error
    print(json.dumps(manifest, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
