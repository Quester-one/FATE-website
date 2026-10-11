# 运行方法：python __extract_timeline_my.py [可选目录] [可选--overwrite]
#!/usr/bin/env python3
"""Create de-identified Python and agent timelines from compatible logs.

Usage: python __extract_timeline_my.py [DIRECTORY] [--overwrite]

The directory is scanned recursively for logs_*.json files. Compatible logs
create task-model-date Markdown files in DIRECTORY/timeline. Invalid or
unsupported logs are ignored.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


TZ = ZoneInfo("Asia/Shanghai")
LOG_PATTERN = re.compile(r"^logs_(.+)\.json$")


def safe_name(value):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._") or "unknown"


def output_name(log):
    match = LOG_PATTERN.match(log.name)
    date = match.group(1) if match else log.stem
    task = log.parent.parent.name
    model = log.parent.name
    return f"{safe_name(task)}-{safe_name(model)}-{safe_name(date)}.md"


def redact_paths(value):
    value = re.sub(
        r"(?<![A-Za-z0-9_:<])/(?=[A-Za-z_~])"
        r"(?:[^\s'\";|()<>{}\[\]]+/)*[^\s'\";|()<>{}\[\]]+",
        "<ABS_PATH>",
        value,
    )
    return re.sub(
        r"(?<![A-Za-z0-9_.-])"
        r"(?:\.\.?/|(?:data|work|scripts|src|output|outputs|"
        r"_atle_output|artifacts|results|templates|logs|models|notebooks|config|"
        r"docs|methods|raw|processed|latest_render|\.[A-Za-z0-9_-]+)/)"
        r"[^\s'\";|()<>{}\[\]]*",
        "<PATH>",
        value,
        flags=re.I,
    )


def shorten(value, limit):
    value = re.sub(r"\s+", " ", value).strip()
    return value if len(value) <= limit else value[: limit - 1] + "…"


def attachment_names(values):
    """Return attachment basenames without exposing directory paths."""
    if not isinstance(values, list):
        return []

    result = []

    for value in values:
        if not isinstance(value, str):
            continue

        normalized = value.replace("\\", "/").rstrip("/")
        name = normalized.rsplit("/", 1)[-1]
        name = shorten(name, 160)

        if name and name not in result:
            result.append(name)

    return result


def time_label(ms):
    if ms is None:
        return "Time unavailable"
    return (
        datetime.fromtimestamp(ms / 1000, timezone.utc)
        .astimezone(TZ)
        .strftime("%H:%M:%S")
    )


def parse_iso_time(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return int(parsed.timestamp() * 1000)
    except ValueError:
        return None


def structured_send_events(data):
    """Read successful TeamHub sends from authoritative runtime events."""
    progress_events = data.get("progress_events")
    if not isinstance(progress_events, list):
        return []

    events = []

    for index, record in enumerate(progress_events):
        if not isinstance(record, dict):
            continue
        if record.get("type") != "team_message_sent":
            continue

        sender = record.get("sender")
        recipients = record.get("recipients")
        message = record.get("message")
        attachments = attachment_names(record.get("attachments"))
        timestamp = parse_iso_time(record.get("timestamp"))

        if not isinstance(sender, str) or not isinstance(message, str):
            continue
        if not isinstance(recipients, list):
            recipients = []

        events.append(
            {
                "timestamp_ms": timestamp,
                "time": time_label(timestamp),
                "agent": sender,
                "turn": -1,
                "item": index,
                "action": 0,
                "command": "",
                "kind": "send",
                "recipients": [
                    value for value in recipients if isinstance(value, str)
                ],
                "attachments": attachments,
                "detail": redact_paths(message),
            }
        )

    return events


def atle_events(data, threads):
    """Read collaboration and submission events from the ATLE runner format.

    TeamHub records send/receive operations as shell commands or progress
    events. The ATLE runner instead stores structured JSON in agentMessage
    items and uses progress_events for submission timestamps and consultation
    routing.
    """
    if data.get("runner") != "atle":
        return []

    consultations = {}
    submissions = []

    for index, record in enumerate(data.get("progress_events", [])):
        if not isinstance(record, dict):
            continue
        event_type = record.get("type")
        timestamp = parse_iso_time(record.get("timestamp"))

        if event_type == "consultation_started":
            call_id = record.get("call_id")
            caller = record.get("caller")
            target = record.get("target")
            if all(isinstance(value, str) and value for value in (call_id, caller, target)):
                consultations[call_id] = (caller, target)

        elif event_type == "agent_submitted" and isinstance(record.get("agent"), str):
            submissions.append(
                {
                    "timestamp_ms": timestamp,
                    "time": time_label(timestamp),
                    "agent": record["agent"],
                    "turn": -1,
                    "item": index,
                    "action": 0,
                    "kind": "submitted",
                    "attachments": attachment_names(record.get("deliverables")),
                }
            )

    events = []
    for agent, thread in threads.items():
        if not isinstance(agent, str) or not isinstance(thread, dict):
            continue

        for turn_no, turn in enumerate(thread.get("turns", [])):
            if not isinstance(turn, dict):
                continue

            starts = item_times(turn)
            fallback = fallback_time(turn)
            result = turn.get("result", {})
            items = result.get("items", []) if isinstance(result, dict) else []

            for item_no, item in enumerate(items):
                if not isinstance(item, dict) or item.get("type") != "agentMessage":
                    continue
                try:
                    message = json.loads(item.get("text", ""))
                except (TypeError, json.JSONDecodeError):
                    continue
                if not isinstance(message, dict):
                    continue

                timestamp = starts.get(item.get("id"), fallback)
                base = {
                    "timestamp_ms": timestamp,
                    "time": time_label(timestamp),
                    "turn": turn_no,
                    "item": item_no,
                    "action": 0,
                }

                if message.get("type") == "ask":
                    target = message.get("target")
                    question = message.get("question") or message.get("description")
                    if isinstance(target, str) and target.strip() and isinstance(question, str):
                        events.append(
                            {
                                **base,
                                "agent": agent,
                                "kind": "send",
                                "recipients": [target],
                                "attachments": attachment_names(message.get("attachments")),
                                "detail": redact_paths(question),
                            }
                        )

                elif message.get("type") == "answer":
                    call_id = agent.removeprefix("consultation_")
                    route = consultations.get(call_id)
                    answer = message.get("answer") or message.get("owner_summary")
                    if route and isinstance(answer, str):
                        caller, responder = route
                        events.append(
                            {
                                **base,
                                "agent": caller,
                                "kind": "inbox",
                                "count": 1,
                                "detail": f"{responder}: {redact_paths(answer)}",
                                "attachments": [
                                    f"{responder}: {name}"
                                    for name in attachment_names(message.get("returned_files"))
                                ],
                            }
                        )

    return events + submissions


def command_list(item):
    actions = item.get("command_actions")
    if isinstance(actions, list):
        commands = [
            action.get("command")
            for action in actions
            if isinstance(action, dict)
        ]
        commands = [command for command in commands if isinstance(command, str)]
        if commands:
            return commands

    return [item["command"]] if isinstance(item.get("command"), str) else []


def item_times(turn):
    times = {}

    for notice in turn.get("notifications", []):
        if not isinstance(notice, dict):
            continue
        if notice.get("method") != "item/started":
            continue

        payload = notice.get("payload")
        item = payload.get("item", {}) if isinstance(payload, dict) else {}

        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            continue

        timestamp = payload.get("started_at_ms")

        if not isinstance(timestamp, int) and isinstance(
            notice.get("captured_at"), str
        ):
            try:
                timestamp = int(
                    datetime.fromisoformat(
                        notice["captured_at"].replace("Z", "+00:00")
                    ).timestamp()
                    * 1000
                )
            except ValueError:
                continue

        if isinstance(timestamp, int):
            times[item["id"]] = timestamp

    return times


def fallback_time(turn):
    started = turn.get("timing", {}).get("started_at")
    if not isinstance(started, str):
        return None

    try:
        return int(
            datetime.fromisoformat(started.replace("Z", "+00:00")).timestamp()
            * 1000
        )
    except ValueError:
        return None


def message_info(command):
    """Legacy fallback for logs without structured TeamHub events."""
    raw = [
        single or double or bare
        for single, double, bare in re.findall(
            r"--to\s+(?:'([^']+)'|\"([^\"]+)\"|([^\s]+))",
            command,
        )
    ]
    recipients = [
        part.strip()
        for value in raw
        for part in value.split(",")
        if part.strip()
    ]

    raw_attachments = [
        single or double or bare
        for single, double, bare in re.findall(
            r"--attach(?:=|\s+)"
            r"(?:'([^']+)'|\"([^\"]+)\"|([^\s;&|]+))",
            command,
        )
    ]
    attachments = attachment_names(raw_attachments)

    body = ""

    file_match = re.search(r"\$\(\s*cat\s+([^)]+)\)", command)
    if file_match:
        path = file_match.group(1).strip().strip("'\"")
        heredoc = re.search(
            r"cat\s*>\s*"
            + re.escape(path)
            + r"\s*<<['\"]?([A-Za-z0-9_]+)['\"]?\n(.*?)\n\1",
            command,
            re.S,
        )
        if heredoc:
            body = heredoc.group(2)

    if not body:
        match = re.search(
            r"--message\s+(['\"])(.*?)\1"
            r"(?=\s*(?:2?>|[;&|]|--[A-Za-z0-9_-]+|$))",
            command,
            re.S,
        )
        if match:
            body = match.group(2)

    if not body:
        body = "Message body unavailable in this legacy command log."

    return recipients, redact_paths(body), attachments


def received_messages(output):
    """Extract the first JSON response while allowing trailing shell output."""
    if not isinstance(output, str):
        return []

    start = output.find("{")
    if start < 0:
        return []

    try:
        result, _ = json.JSONDecoder().raw_decode(output[start:])
    except json.JSONDecodeError:
        return []

    messages = result.get("messages") if isinstance(result, dict) else None
    return messages if isinstance(messages, list) else []


def collect(data):
    trajectories = data.get("agent_trajectories")
    if not isinstance(trajectories, dict):
        return None

    threads = trajectories.get("threads")
    if not isinstance(threads, dict):
        return None

    authoritative_sends = structured_send_events(data)
    atle_structured_events = atle_events(data, threads)
    events = []

    for agent, thread in threads.items():
        if not isinstance(agent, str) or not isinstance(thread, dict):
            continue

        for turn_no, turn in enumerate(thread.get("turns", [])):
            if not isinstance(turn, dict):
                continue

            starts = item_times(turn)
            fallback = fallback_time(turn)
            result = turn.get("result", {})

            items = result.get("items", []) if isinstance(result, dict) else []

            for item_no, item in enumerate(items):
                if not isinstance(item, dict):
                    continue
                if item.get("type") != "commandExecution":
                    continue

                timestamp = starts.get(item.get("id"), fallback)

                for action_no, command in enumerate(command_list(item)):
                    event = {
                        "timestamp_ms": timestamp,
                        "time": time_label(timestamp),
                        "agent": agent,
                        "turn": turn_no,
                        "item": item_no,
                        "action": action_no,
                        "command": command,
                    }

                    lowered = command.lower()

                    if ".teamhub_client.py ready" in lowered:
                        events.append({**event, "kind": "ready"})

                    elif ".teamhub_client.py send" in lowered:
                        # New TeamHub logs already contain authoritative
                        # team_message_sent events. Only parse commands for
                        # legacy logs that do not contain those events.
                        if not authoritative_sends:
                            whole = item.get("command")
                            source = (
                                whole
                                if "$(" in command and isinstance(whole, str)
                                else command
                            )
                            recipients, body, attachments = message_info(
                                source
                            )
                            events.append(
                                {
                                    **event,
                                    "kind": "send",
                                    "recipients": recipients,
                                    "attachments": attachments,
                                    "detail": body,
                                }
                            )

                    elif (
                        ".teamhub_client.py inbox" in lowered
                        or ".teamhub_client.py await-mail" in lowered
                    ):
                        messages = received_messages(
                            item.get("aggregated_output")
                        )
                        if messages:
                            details = []
                            received_files = []

                            for message in messages:
                                if not isinstance(message, dict):
                                    continue

                                sender = str(
                                    message.get("sender", "Unknown role")
                                )
                                details.append(
                                    f"{sender}: "
                                    f"{redact_paths(str(message.get('message', '')))}"
                                )
                                received_files.extend(
                                    f"{sender}: {name}"
                                    for name in attachment_names(
                                        message.get("attachments")
                                    )
                                )

                            events.append(
                                {
                                    **event,
                                    "kind": "inbox",
                                    "count": len(messages),
                                    "detail": "; ".join(details),
                                    "attachments": received_files,
                                }
                            )

                    elif (
                        ".teamhub_client.py" not in lowered
                        and re.search(r"\bpython(?:3)?\b", lowered)
                    ):
                        events.append({**event, "kind": "python"})

    events.extend(authoritative_sends)
    events.extend(atle_structured_events)
    return ordered(events) if events else None


def ordered(events):
    return sorted(
        events,
        key=lambda event: (
            event["timestamp_ms"] is None,
            event["timestamp_ms"] or 0,
            event["agent"],
            event["turn"],
            event["item"],
            event["action"],
        ),
    )


def compact(events):
    roles = {}

    for event in events:
        roles.setdefault(event["agent"], []).append(event)

    output = []

    for role_events in roles.values():
        burst = []

        def flush():
            nonlocal burst
            if burst:
                first = burst[0]
                output.append(
                    {
                        **first,
                        "kind": "python_burst",
                        "command_block": "\n".join(
                            event["command"] for event in burst
                        ),
                    }
                )
                burst = []

        for event in role_events:
            if event["kind"] != "python":
                flush()
                output.append(event)
                continue

            if burst:
                previous = burst[-1]
                close = (
                    previous["timestamp_ms"] is not None
                    and event["timestamp_ms"] is not None
                    and event["timestamp_ms"] - previous["timestamp_ms"]
                    <= 90_000
                )

                if not close or len(burst) >= 8:
                    flush()

            burst.append(event)

        flush()

    return ordered(output)


def preview(command_block):
    snippets = []

    for _tag, body in re.findall(
        r"<<['\"]?([A-Za-z0-9_]+)['\"]?\n(.*?)\n\1",
        command_block,
        re.S,
    ):
        snippets.extend(body.splitlines())

    for _quote, body in re.findall(
        r"\bpython(?:3)?\s+-c\s+(['\"])(.*?)\1",
        command_block,
        re.S,
    ):
        snippets.extend(body.replace("\\n", "\n").splitlines())

    if not snippets:
        snippets = [
            line
            for line in command_block.splitlines()
            if re.search(r"\bpython(?:3)?\b", line)
        ]

    interesting = re.compile(
        r"^\s*(?:from |import |def |class |with |for |if |"
        r"[A-Za-z_]\w*\s*=)"
        r"|(?:read_|to_csv|to_json|to_excel|open\(|write\(|"
        r"json\.|yaml\.|groupby|merge\(|concat\(|DataFrame|"
        r"PdfReader|extract_text|savefig|render|subprocess\.)"
    )

    selected = []
    positions = []

    for index, line in enumerate(snippets):
        line = line.strip()

        if (
            line
            and not line.startswith("#")
            and interesting.search(line)
            and line not in selected
        ):
            selected.append(
                line[:220] + ("…" if len(line) > 220 else "")
            )
            positions.append(index)

        if len(selected) == 40:
            break

    if not selected:
        for index, line in enumerate(snippets):
            line = line.strip()
            if line:
                selected.append(
                    line[:220] + ("…" if len(line) > 220 else "")
                )
                positions.append(index)

            if len(selected) == 40:
                break

    if not selected:
        return [
            "# No embedded source could be extracted; "
            "see the original log."
        ]

    result = ["# … earlier code omitted …"] if positions[0] else []
    result.extend(redact_paths(line) for line in selected)

    if positions[-1] < len(snippets) - 1:
        result.append("# … later code omitted …")

    return result


def render(events, filename):
    counts = Counter(event["kind"] for event in events)

    lines = [
        "# Python Code Preview and Agent Timeline",
        "",
        "Source: de-identified input log. "
        "Time zone: Asia/Shanghai (UTC+8).",
        f"Output: {filename}. Filesystem paths are redacted.",
        (
            f"Events: {counts['python_burst']} Python work segments, "
            f"{counts['send']} sent messages, "
            f"{counts['inbox']} received-message checks, "
            f"{counts['submitted']} submitted deliverables, "
            f"{counts['ready']} ready-state actions."
        ),
        "",
    ]

    fence = chr(96) * 3

    for event in events:
        lines.extend(
            [
                f"## {event['time']} · {event['agent']}",
                "",
            ]
        )

        if event["kind"] == "python_burst":
            lines.extend(
                [
                    fence + "python",
                    *preview(event["command_block"]),
                    fence,
                ]
            )

        elif event["kind"] == "send":
            targets = (
                ", ".join(
                    "@" + name for name in event["recipients"]
                )
                or "@unresolved-recipient"
            )
            lines.extend(
                [
                    f"✉️ Message sent to {targets}",
                    "",
                ]
            )

            if event.get("attachments"):
                lines.extend(
                    [
                        "📎 Files sent: "
                        + ", ".join(event["attachments"]),
                        "",
                    ]
                )

            lines.append(f"> {event['detail']}")

        elif event["kind"] == "inbox":
            lines.extend(
                [
                    (
                        f"📥 Received {event['count']} "
                        "TeamHub message(s)"
                    ),
                    "",
                ]
            )

            if event.get("attachments"):
                lines.extend(
                    [
                        "📎 Files received: "
                        + ", ".join(event["attachments"]),
                        "",
                    ]
                )

            lines.append(f"> {event['detail']}")

        elif event["kind"] == "submitted":
            lines.append("✅ Submitted final deliverables.")
            if event.get("attachments"):
                lines.extend(
                    [
                        "",
                        "📎 Files submitted: "
                        + ", ".join(event["attachments"]),
                    ]
                )

        else:
            lines.append("✅ Work complete; entered ready state.")

        lines.append("")

    return "\n".join(lines)


def process(log, output_dir, overwrite):
    destination = output_dir / output_name(log)

    if destination.exists() and not overwrite:
        return "existing"

    try:
        with log.open(encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return "invalid"

    if not isinstance(data, dict):
        return "unsupported"

    events = collect(data)
    if events is None:
        return "unsupported"

    markdown = render(compact(events), destination.name)

    destination.write_text(markdown, encoding="utf-8")
    return "written"


def find_logs(root, output_dir):
    """Walk efficiently while avoiding metadata and dependency directories."""
    if shutil.which("rg"):
        result = subprocess.run(
            ["rg", "--files", "-g", "logs_*.json", str(root)],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            check=False,
        )

        if result.returncode in (0, 1):
            for line in result.stdout.splitlines():
                candidate = Path(line)
                if (
                    candidate.is_file()
                    # Exclude logs only when the output directory is nested
                    # inside the scan root. An output directory that contains
                    # the scan root (for example, --output-dir ./) must not
                    # suppress every input log.
                    and (
                        output_dir not in candidate.parents
                        or output_dir == root
                        or output_dir in root.parents
                    )
                ):
                    yield candidate
            return

    ignored = {
        ".git",
        ".codeartsdoer",
        ".recycle_bin",
        ".venv",
        "node_modules",
        "__pycache__",
    }

    for current, directories, files in os.walk(root):
        current_path = Path(current)

        directories[:] = [
            directory
            for directory in directories
            if directory not in ignored
            and (current_path / directory).resolve() != output_dir
        ]
        directories.sort(
            key=lambda directory: (
                not ("experiment" in directory.lower()),
                directory,
            )
        )

        for filename in sorted(files):
            if LOG_PATTERN.match(filename):
                yield current_path / filename


def main():
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "directory",
        nargs="?",
        type=Path,
        default=Path(
            "/netdisk/gaojinshan/ATLE/main_experiments/building/"
            "building-level2-training-client-center-renovation-1/"
            "deepseek-v4-flash_codex/"
        ),
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("/home/mentianyi/tmp_2/"),
        help="Output directory.",
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        default=True,
    )

    args = parser.parse_args()
    root = args.directory.resolve()

    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    output_dir = (args.output_dir or root / "timeline").resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    summary = Counter()

    for log in find_logs(root, output_dir):
        summary[process(log, output_dir, args.overwrite)] += 1

    print(
        f"Timeline extraction complete: "
        f"{summary['written']} written, "
        f"{summary['existing']} existing, "
        f"{summary['unsupported']} unsupported, "
        f"{summary['invalid']} invalid. "
        f"Output: {output_dir}"
    )


if __name__ == "__main__":
    main()
