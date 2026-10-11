#!/usr/bin/env python3
"""Download a reproducible public-data snapshot for the US-JPX benchmark.

No paid API is required.  Nasdaq Trader and SEC provide the security master,
Yahoo Finance provides raw daily OHLCV/corporate actions, and SEC EDGAR
provides point-in-time filing metadata plus XBRL facts.  Downloads are
resumable and every completed file is hashed in a local manifest.

Recommended two-pass workflow:

1. Run this script normally to acquire the candidate master and Yahoo history.
2. Build once to freeze ``universe.csv``.
3. Run again with ``--sec-universe .../universe.csv`` to acquire EDGAR data for
   only the selected universe, then rebuild.

Shared script: identical copies live in
``benchmarks/finance/us_equities_cross_sectional_forecasting/`` and
``benchmarks/finance/us_equities_iqc_alpha/`` because both task.json files list
it in ``data_file``.  Edit one copy, then re-copy to the other; the two must stay
byte-identical.  Run it from the repository root.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import os
import random
import re
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


DEFAULT_OUTPUT = Path("data/finance/us_equities/raw/public")
DEFAULT_MANIFEST = Path("data/finance/us_equities/source_manifest.local.json")
SEC_USER_AGENT_ENV = "SEC_USER_AGENT"
NASDAQ_LISTED_URL = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt"
OTHER_LISTED_URL = "https://www.nasdaqtrader.com/dynamic/SymDir/otherlisted.txt"
SEC_TICKERS_URL = "https://www.sec.gov/files/company_tickers_exchange.json"
SEC_SUBMISSIONS_ROOT = "https://data.sec.gov/submissions"
SEC_FACTS_ROOT = "https://data.sec.gov/api/xbrl/companyfacts"
YAHOO_CHART_ROOT = "https://query1.finance.yahoo.com/v8/finance/chart"

MARKET_SYMBOLS = (
    "SPY", "QQQ", "IWM", "DIA", "VTI",
    "XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY",
    "^VIX", "^VXN", "^TNX", "^IRX", "^FVX", "^TYX",
)

AUXILIARY_URLS = {
    "cboe/total_put_call_ratio.csv":
        "https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/totalpc.csv",
    "cboe/vix_history.csv":
        "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv",
    "cboe/vix9d_history.csv":
        "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv",
    "cboe/vix3m_history.csv":
        "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv",
    "cboe/vvix_history.csv":
        "https://cdn.cboe.com/api/global/us_indices/daily_prices/VVIX_History.csv",
    "cboe/skew_history.csv":
        "https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv",
}

_EXCLUDED_NAME = re.compile(
    r"\b(?:WARRANTS?|RIGHTS?|UNITS?|PREFERRED|PREFERENCE|DEPOSITARY SHARES?|"
    r"NOTES?|BONDS?|DEBENTURES?|ETF|ETN|EXCHANGE[ -]TRADED|FUND|TRUST CERTIFICATES?)\b",
    re.IGNORECASE,
)

_EXCLUDED_TRUST_PRODUCT = re.compile(
    r"\b(?:TERM TRUST|(?:GOLD|SILVER|BITCOIN|ETHEREUM) TRUST)\b",
    re.IGNORECASE,
)


class DownloadError(RuntimeError):
    """A provider response could not satisfy the snapshot contract."""


def _read_env_value(path: Path, name: str) -> str | None:
    if not path.is_file():
        return None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        key, separator, value = line.partition("=")
        if separator and key.strip() == name:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
                value = value[1:-1]
            return value or None
    return None


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _atomic_bytes(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def _atomic_gzip_json(path: Path, payload: object) -> None:
    buffer = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buffer, mtime=0) as handle:
        handle.write(
            (json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n").encode(
                "utf-8"
            )
        )
    _atomic_bytes(path, buffer.getvalue())


def _atomic_csv(path: Path, rows: list[dict[str, object]], columns: list[str]) -> None:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    _atomic_bytes(path, buffer.getvalue().encode("utf-8"))


def _request_bytes(
    url: str,
    *,
    user_agent: str,
    retries: int = 6,
    timeout: float = 90.0,
) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": user_agent,
            "Accept": "application/json,text/plain,*/*",
            "Accept-Encoding": "identity",
        },
    )
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            retryable = error.code in {408, 425, 429} or 500 <= error.code < 600
            if not retryable or attempt >= retries:
                detail = error.read(500).decode("utf-8", errors="replace")
                raise DownloadError(f"HTTP {error.code} for {url}: {detail}") from error
            retry_after = error.headers.get("Retry-After")
            try:
                delay = float(retry_after) if retry_after else min(60.0, 2**attempt)
            except ValueError:
                delay = min(60.0, 2**attempt)
            time.sleep(delay + random.random() * 0.3)
        except (urllib.error.URLError, TimeoutError) as error:
            if attempt >= retries:
                raise DownloadError(f"Request failed for {url}: {type(error).__name__}") from error
            time.sleep(min(60.0, 2**attempt) + random.random() * 0.3)
    raise AssertionError("unreachable")


def _download_file(url: str, path: Path, *, user_agent: str, force: bool) -> bytes:
    if path.is_file() and not force:
        return path.read_bytes()
    payload = _request_bytes(url, user_agent=user_agent)
    _atomic_bytes(path, payload)
    return payload


def _pipe_rows(payload: bytes) -> list[dict[str, str]]:
    text = payload.decode("utf-8-sig", errors="replace")
    rows = list(csv.DictReader(io.StringIO(text), delimiter="|"))
    return [row for row in rows if row and not str(next(iter(row.values()), "")).startswith("File Creation")]


def _normal_symbol(value: object) -> str:
    return str(value or "").strip().upper()


def _yahoo_symbol(symbol: str) -> str:
    # Nasdaq/NYSE use dots for share classes; Yahoo uses a hyphen.
    return symbol.replace(".", "-")


def _common_stock_candidate(symbol: str, name: str, *, etf: str, test: str) -> bool:
    if not symbol or etf.upper() == "Y" or test.upper() == "Y":
        return False
    if any(character in symbol for character in ("^", "/", "$")):
        return False
    if len(symbol) > 10 or _EXCLUDED_NAME.search(name) or _EXCLUDED_TRUST_PRODUCT.search(name):
        return False
    return True


def build_security_master(
    output: Path,
    *,
    user_agent: str,
    force: bool,
) -> list[dict[str, object]]:
    reference = output / "reference"
    nasdaq_payload = _download_file(
        NASDAQ_LISTED_URL, reference / "nasdaqlisted.txt", user_agent=user_agent, force=force
    )
    other_payload = _download_file(
        OTHER_LISTED_URL, reference / "otherlisted.txt", user_agent=user_agent, force=force
    )
    try:
        sec_payload = _download_file(
            SEC_TICKERS_URL,
            reference / "company_tickers_exchange.json",
            user_agent=user_agent,
            force=force,
        )
        sec = json.loads(sec_payload)
        sec_rows = sec["data"]
        fields = sec["fields"]
    except DownloadError as error:
        # SEC can temporarily throttle a shared IP.  Nasdaq + Yahoo acquisition
        # remains useful; a later run with SEC_USER_AGENT and --force fills CIKs.
        print(f"Warning: SEC ticker mapping unavailable ({error}); CIKs left blank", flush=True)
        sec_rows, fields = [], []
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        raise DownloadError("SEC company_tickers_exchange.json has an invalid schema") from error
    sec_by_ticker: dict[str, dict[str, object]] = {}
    for values in sec_rows:
        row = dict(zip(fields, values))
        ticker = _normal_symbol(row.get("ticker"))
        if ticker:
            sec_by_ticker[ticker] = row

    candidates: dict[str, dict[str, object]] = {}
    for row in _pipe_rows(nasdaq_payload):
        symbol = _normal_symbol(row.get("Symbol"))
        name = str(row.get("Security Name") or "").strip()
        if not _common_stock_candidate(
            symbol, name, etf=str(row.get("ETF") or ""), test=str(row.get("Test Issue") or "")
        ):
            continue
        candidates[symbol] = {
            "ticker": symbol,
            "yahoo_symbol": _yahoo_symbol(symbol),
            "name": name,
            "exchange": "Nasdaq",
            "market_category": str(row.get("Market Category") or ""),
            "financial_status": str(row.get("Financial Status") or ""),
        }
    exchange_names = {"A": "NYSE American", "N": "NYSE", "P": "NYSE Arca", "Z": "Cboe"}
    for row in _pipe_rows(other_payload):
        symbol = _normal_symbol(row.get("ACT Symbol"))
        name = str(row.get("Security Name") or "").strip()
        if not _common_stock_candidate(
            symbol, name, etf=str(row.get("ETF") or ""), test=str(row.get("Test Issue") or "")
        ):
            continue
        candidates[symbol] = {
            "ticker": symbol,
            "yahoo_symbol": _yahoo_symbol(symbol),
            "name": name,
            "exchange": exchange_names.get(str(row.get("Exchange") or ""), str(row.get("Exchange") or "")),
            "market_category": "",
            "financial_status": "",
        }

    rows: list[dict[str, object]] = []
    for ticker, candidate in sorted(candidates.items()):
        sec_row = sec_by_ticker.get(ticker) or sec_by_ticker.get(_yahoo_symbol(ticker)) or {}
        cik = sec_row.get("cik")
        candidate.update(
            {
                "cik": f"{int(cik):010d}" if cik not in (None, "") else "",
                "sec_name": str(sec_row.get("name") or ""),
                "sec_exchange": str(sec_row.get("exchange") or ""),
                "is_sec_registered": bool(sec_row),
            }
        )
        rows.append(candidate)
    if len(rows) < 2000:
        raise DownloadError(f"Only {len(rows)} common-stock candidates survived reference filters")
    columns = [
        "ticker", "yahoo_symbol", "name", "exchange", "market_category", "financial_status",
        "cik", "sec_name", "sec_exchange", "is_sec_registered",
    ]
    _atomic_csv(reference / "security_master.csv", rows, columns)
    return rows


def _load_security_master(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise FileNotFoundError(path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def _date_epoch(date: dt.date) -> int:
    return int(dt.datetime.combine(date, dt.time(), tzinfo=dt.timezone.utc).timestamp())


def _yahoo_url(symbol: str, start: dt.date, end: dt.date) -> str:
    query = urllib.parse.urlencode(
        {
            "period1": _date_epoch(start),
            "period2": _date_epoch(end + dt.timedelta(days=1)),
            "interval": "1d",
            "events": "div,splits",
            "includeAdjustedClose": "true",
        }
    )
    return f"{YAHOO_CHART_ROOT}/{urllib.parse.quote(symbol, safe='')}?{query}"


def _symbol_filename(symbol: str) -> str:
    return urllib.parse.quote(symbol, safe="") + ".json.gz"


def _download_yahoo_symbol(
    symbol: str,
    path: Path,
    start: dt.date,
    end: dt.date,
    *,
    force: bool,
) -> tuple[str, str | None]:
    if path.is_file() and not force:
        return symbol, None
    try:
        raw = _request_bytes(
            _yahoo_url(symbol, start, end),
            user_agent="Mozilla/5.0 (compatible; ATLE-US-JPX/2.0)",
        )
        payload = json.loads(raw)
        chart = payload.get("chart") if isinstance(payload, dict) else None
        result = chart.get("result") if isinstance(chart, dict) else None
        error = chart.get("error") if isinstance(chart, dict) else None
        if error or not isinstance(result, list) or not result:
            raise DownloadError(f"Yahoo returned no chart: {error!r}")
        timestamps = result[0].get("timestamp")
        if not isinstance(timestamps, list) or len(timestamps) < 2:
            raise DownloadError("Yahoo chart has fewer than two observations")
        snapshot = {
            "schema_version": 2,
            "provider": "yahoo_finance_chart",
            "symbol": symbol,
            "requested_range": [start.isoformat(), end.isoformat()],
            "retrieved_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "chart": result[0],
        }
        _atomic_gzip_json(path, snapshot)
        return symbol, None
    except (DownloadError, json.JSONDecodeError, KeyError, TypeError) as error:
        return symbol, f"{type(error).__name__}: {str(error)[:300]}"


def download_yahoo(
    rows: list[dict[str, str]],
    output: Path,
    start: dt.date,
    end: dt.date,
    *,
    workers: int,
    force: bool,
    maximum: int | None,
) -> list[dict[str, str]]:
    selected = rows[:maximum] if maximum is not None else rows
    failures: list[dict[str, str]] = []
    price_root = output / "yahoo" / "prices"
    tasks = [
        (
            row["yahoo_symbol"],
            price_root / _symbol_filename(row["yahoo_symbol"]),
            start,
            end,
        )
        for row in selected
    ]
    completed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        future_map = {
            executor.submit(_download_yahoo_symbol, *task, force=force): task[0] for task in tasks
        }
        for future in concurrent.futures.as_completed(future_map):
            symbol, error = future.result()
            completed += 1
            if error:
                failures.append({"symbol": symbol, "error": error})
            if completed % 100 == 0 or completed == len(tasks):
                print(
                    f"Yahoo prices: {completed}/{len(tasks)}; failures={len(failures)}",
                    flush=True,
                )
    _atomic_csv(output / "yahoo" / "failures.csv", failures, ["symbol", "error"])
    return failures


def download_market(
    output: Path, start: dt.date, end: dt.date, *, force: bool, workers: int
) -> None:
    rows = [{"yahoo_symbol": symbol} for symbol in MARKET_SYMBOLS]
    root = output / "yahoo" / "market"
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(workers, 4)) as executor:
        futures = [
            executor.submit(
                _download_yahoo_symbol,
                row["yahoo_symbol"],
                root / _symbol_filename(row["yahoo_symbol"]),
                start,
                end,
                force=force,
            )
            for row in rows
        ]
        errors = [result for result in (future.result() for future in futures) if result[1]]
    if errors:
        print(f"Warning: {len(errors)} market series failed", flush=True)


def download_auxiliary(output: Path, *, force: bool) -> None:
    """Acquire market-level options, rates, credit and dollar context."""
    failures: list[str] = []
    for relative, url in AUXILIARY_URLS.items():
        path = output / "auxiliary" / relative
        if path.is_file() and not force:
            continue
        try:
            payload = _request_bytes(
                url,
                user_agent="Mozilla/5.0 (compatible; ATLE-US-JPX/2.0)",
                retries=1,
                timeout=30.0,
            )
            _atomic_bytes(path, payload)
        except DownloadError as error:
            failures.append(f"{relative}: {error}")
    if failures:
        print(f"Warning: {len(failures)} auxiliary series failed", flush=True)


def _read_universe_ciks(path: Path, security_master: Path | None = None) -> list[str]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    cik_by_ticker: dict[str, str] = {}
    if security_master is not None and security_master.is_file():
        with security_master.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                ticker = _normal_symbol(row.get("ticker"))
                cik = str(row.get("cik") or "").strip()
                if ticker and cik:
                    cik_by_ticker[ticker] = cik.zfill(10)
    ciks = sorted(
        {
            str(row.get("cik") or cik_by_ticker.get(_normal_symbol(row.get("ticker")), "")).zfill(10)
            for row in rows
            if row.get("cik") or cik_by_ticker.get(_normal_symbol(row.get("ticker")))
        }
    )
    if not ciks:
        raise DownloadError(f"Universe contains no CIK values: {path}")
    return ciks


def _download_sec_cik(
    cik: str,
    output: Path,
    *,
    user_agent: str,
    force: bool,
) -> tuple[str, str | None]:
    paths = {
        "submissions": (
            f"{SEC_SUBMISSIONS_ROOT}/CIK{cik}.json",
            output / "sec" / "submissions" / f"CIK{cik}.json.gz",
        ),
        "companyfacts": (
            f"{SEC_FACTS_ROOT}/CIK{cik}.json",
            output / "sec" / "companyfacts" / f"CIK{cik}.json.gz",
        ),
    }
    try:
        for kind, (url, path) in paths.items():
            if path.is_file() and not force:
                continue
            payload = json.loads(_request_bytes(url, user_agent=user_agent))
            if not isinstance(payload, dict):
                raise DownloadError(f"SEC {kind} response is not an object")
            _atomic_gzip_json(
                path,
                {
                    "schema_version": 2,
                    "provider": "sec_edgar",
                    "retrieved_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                    "source_url": url,
                    "payload": payload,
                },
            )
        return cik, None
    except (DownloadError, json.JSONDecodeError) as error:
        return cik, f"{type(error).__name__}: {str(error)[:300]}"


def download_sec_universe(
    universe: Path,
    output: Path,
    *,
    user_agent: str,
    force: bool,
    requests_per_second: float,
    workers: int,
) -> None:
    all_ciks = _read_universe_ciks(universe, output / "reference" / "security_master.csv")
    ciks = [
        cik
        for cik in all_ciks
        if force
        or not (output / "sec" / "submissions" / f"CIK{cik}.json.gz").is_file()
        or not (output / "sec" / "companyfacts" / f"CIK{cik}.json.gz").is_file()
    ]
    print(
        f"SEC resume: {len(all_ciks) - len(ciks)} complete; {len(ciks)} issuers need requests",
        flush=True,
    )
    failures: list[dict[str, str]] = []
    # Each issuer normally causes two SEC requests.  Pace issuer starts at
    # 2/rate while allowing network waits to overlap; the average remains at
    # or below the requested HTTP request rate.
    interval = 2.0 / requests_per_second
    completed = 0

    def collect(done: set[concurrent.futures.Future[tuple[str, str | None]]]) -> None:
        nonlocal completed
        for future in done:
            cik, error = future.result()
            completed += 1
            if error:
                failures.append({"cik": cik, "error": error})
            if completed % 100 == 0 or completed == len(ciks):
                print(
                    f"SEC issuers: {completed}/{len(ciks)}; failures={len(failures)}",
                    flush=True,
                )

    pending: set[concurrent.futures.Future[tuple[str, str | None]]] = set()
    next_start = time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        for cik in ciks:
            delay = next_start - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            pending.add(
                executor.submit(
                    _download_sec_cik,
                    cik,
                    output,
                    user_agent=user_agent,
                    force=force,
                )
            )
            next_start = time.monotonic() + interval
            if len(pending) >= workers * 2:
                done, pending = concurrent.futures.wait(
                    pending, return_when=concurrent.futures.FIRST_COMPLETED
                )
                collect(done)
        for future in concurrent.futures.as_completed(pending):
            collect({future})
    _atomic_csv(output / "sec" / "failures.csv", failures, ["cik", "error"])


def _write_manifest(
    output: Path,
    destination: Path,
    start: dt.date,
    end: dt.date,
    failures: int,
) -> dict[str, object]:
    files: dict[str, dict[str, object]] = {}
    for path in sorted(item for item in output.rglob("*") if item.is_file()):
        relative = str(path.relative_to(output))
        files[relative] = {"bytes": path.stat().st_size, "sha256": sha256(path)}
    recorded_failures = failures
    failure_path = output / "yahoo" / "failures.csv"
    if failure_path.is_file():
        with failure_path.open(encoding="utf-8-sig", newline="") as handle:
            recorded_failures = max(recorded_failures, sum(1 for _ in csv.DictReader(handle)))
    manifest: dict[str, object] = {
        "schema_version": 2,
        "dataset_id": "us_equities_jpx_public_sources",
        "providers": ["nasdaq_trader", "sec_edgar", "yahoo_finance", "cboe"],
        "requested_range": [start.isoformat(), end.isoformat()],
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "raw_root": str(output.resolve()),
        "yahoo_price_files": sum(name.startswith("yahoo/prices/") for name in files),
        "sec_companyfacts_files": sum(name.startswith("sec/companyfacts/") for name in files),
        "sec_submissions_files": sum(name.startswith("sec/submissions/") for name in files),
        "yahoo_failures": recorded_failures,
        "credentials_persisted": False,
        "files": files,
        "license_notice": (
            "Raw provider data remains local. Review current Yahoo, Nasdaq Trader and SEC terms "
            "before redistribution. This manifest is safe to publish only after removing raw_root."
        ),
    }
    _atomic_bytes(
        destination,
        (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8"),
    )
    return manifest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-date", default="2015-01-01")
    parser.add_argument("--end-date", default=dt.date.today().isoformat())
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--max-symbols", type=int)
    parser.add_argument("--sec-universe", type=Path)
    parser.add_argument("--sec-user-agent", default=os.environ.get(SEC_USER_AGENT_ENV, ""))
    parser.add_argument("--env-file", type=Path, default=Path(".env"))
    parser.add_argument("--sec-requests-per-second", type=float, default=5.0)
    parser.add_argument("--sec-workers", type=int, default=8)
    parser.add_argument("--skip-reference", action="store_true")
    parser.add_argument("--skip-prices", action="store_true")
    parser.add_argument("--skip-market", action="store_true")
    parser.add_argument("--skip-auxiliary", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        start, end = dt.date.fromisoformat(args.start_date), dt.date.fromisoformat(args.end_date)
    except ValueError as error:
        raise SystemExit("Dates must use YYYY-MM-DD") from error
    if start > end:
        raise SystemExit("--start-date must not be after --end-date")
    if args.workers < 1 or args.workers > 16:
        raise SystemExit("--workers must be between 1 and 16")
    if not 0 < args.sec_requests_per_second <= 10:
        raise SystemExit("--sec-requests-per-second must be in (0, 10]")
    if not 1 <= args.sec_workers <= 16:
        raise SystemExit("--sec-workers must be between 1 and 16")
    if args.dry_run:
        print(
            json.dumps(
                {
                    "providers": ["nasdaq_trader", "sec_edgar", "yahoo_finance", "cboe"],
                    "range": [start.isoformat(), end.isoformat()],
                    "maximum_symbols": args.max_symbols,
                    "sec_universe": str(args.sec_universe) if args.sec_universe else None,
                    "output_dir": str(args.output_dir),
                },
                indent=2,
            )
        )
        return
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    sec_user_agent = args.sec_user_agent or _read_env_value(args.env_file, SEC_USER_AGENT_ENV)
    generic_agent = sec_user_agent or "Mozilla/5.0 (compatible; ATLE-US-JPX/2.0)"
    try:
        if not args.skip_reference:
            rows = build_security_master(output, user_agent=generic_agent, force=args.force)
        else:
            rows = _load_security_master(output / "reference" / "security_master.csv")
        failures: list[dict[str, str]] = []
        if not args.skip_prices:
            failures = download_yahoo(
                rows,
                output,
                start,
                end,
                workers=args.workers,
                force=args.force,
                maximum=args.max_symbols,
            )
        if not args.skip_market:
            download_market(output, start, end, force=args.force, workers=args.workers)
        if not args.skip_auxiliary:
            download_auxiliary(output, force=args.force)
        if args.sec_universe:
            if not sec_user_agent or "@" not in sec_user_agent:
                raise DownloadError(
                    "SEC requires a descriptive User-Agent with contact email; set SEC_USER_AGENT "
                    "or pass --sec-user-agent. It is sent in HTTP headers and never persisted."
                )
            download_sec_universe(
                args.sec_universe.resolve(),
                output,
                user_agent=sec_user_agent,
                force=args.force,
                requests_per_second=args.sec_requests_per_second,
                workers=args.sec_workers,
            )
        manifest = _write_manifest(output, args.manifest.resolve(), start, end, len(failures))
    except (DownloadError, FileNotFoundError) as error:
        raise SystemExit(str(error)) from error
    summary = {key: value for key, value in manifest.items() if key != "files"}
    summary["manifest_files"] = len(manifest["files"])
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
