#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path


VALID_STATUSES = {"confirmed", "rejected", "inconclusive"}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug:
        raise ValueError("task slug must contain letters or digits")
    return slug


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="append an experiment record to experiments.jsonl")
    parser.add_argument("task_slug", help="task slug or freeform task name")
    parser.add_argument("--repo-root", default=".", help="repo root containing docs/")
    parser.add_argument("--hypothesis", required=True)
    parser.add_argument("--action", required=True)
    parser.add_argument("--expected-signal", required=True)
    parser.add_argument("--result", required=True)
    parser.add_argument("--decision", required=True)
    parser.add_argument("--status", required=True, choices=sorted(VALID_STATUSES))
    parser.add_argument("--evidence", action="append", default=[], help="repeat for each evidence reference")
    parser.add_argument("--promote-to-playbook", action="store_true")
    parser.add_argument("--playbook-note", default="")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(args.repo_root).expanduser().resolve()
    slug = slugify(args.task_slug)
    target = repo_root / "docs" / "execution" / slug / "experiments.jsonl"
    if not target.exists():
        raise SystemExit(f"missing experiments log: {target}")

    record = {
        "experiment_id": uuid.uuid4().hex[:12],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "task_slug": slug,
        "hypothesis": args.hypothesis.strip(),
        "action": args.action.strip(),
        "expected_signal": args.expected_signal.strip(),
        "result": args.result.strip(),
        "decision": args.decision.strip(),
        "status": args.status,
        "evidence": [item.strip() for item in args.evidence if item.strip()],
        "promote_to_playbook": bool(args.promote_to_playbook),
        "playbook_note": args.playbook_note.strip(),
    }
    with target.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=True) + "\n")
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
