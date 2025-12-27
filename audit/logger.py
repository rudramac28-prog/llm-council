import json
from datetime import datetime
from pathlib import Path


AUDIT_LOG_PATH = Path("audit_logs/council_audit.jsonl")


def write_audit_log(entry: dict):
    AUDIT_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    entry_with_timestamp = {
        "timestamp": datetime.utcnow().isoformat(),
        **entry
    }

    with open(AUDIT_LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry_with_timestamp, ensure_ascii=False) + "\n")
