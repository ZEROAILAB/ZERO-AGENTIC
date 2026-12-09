"""Session schema and atomic JSONL snapshot persistence prototype."""
from __future__ import annotations

import json
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class SessionEvent:
    kind: str
    payload: dict[str, Any]
    created_at: str = field(default_factory=utc_now)
    event_id: str = field(default_factory=lambda: str(uuid.uuid4()))


@dataclass
class Session:
    session_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    project_root: str = ""
    created_at: str = field(default_factory=utc_now)
    updated_at: str = field(default_factory=utc_now)
    events: list[SessionEvent] = field(default_factory=list)

    def append(self, kind: str, payload: dict[str, Any]) -> SessionEvent:
        event = SessionEvent(kind=kind, payload=payload)
        self.events.append(event)
        self.updated_at = utc_now()
        return event


def save_jsonl(session: Session, path: str | Path) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    rows = [{"type": "session", "data": {
        "session_id": session.session_id,
        "project_root": session.project_root,
        "created_at": session.created_at,
        "updated_at": session.updated_at,
    }}]
    rows.extend({"type": "event", "data": asdict(event)} for event in session.events)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    try:
        with temporary.open("w", encoding="utf-8") as stream:
            for row in rows:
                stream.write(json.dumps(row, ensure_ascii=False) + "\n")
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


def load_jsonl(path: str | Path) -> Session:
    rows = [
        json.loads(line)
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not rows or rows[0].get("type") != "session":
        raise ValueError("Invalid ZERO Agentic session file")
    data = rows[0]["data"]
    session = Session(
        session_id=data["session_id"],
        project_root=data["project_root"],
        created_at=data["created_at"],
        updated_at=data["updated_at"],
    )
    for row in rows[1:]:
        if row.get("type") != "event":
            raise ValueError("Unknown session record type")
        session.events.append(SessionEvent(**row["data"]))
    return session
