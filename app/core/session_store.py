import time
from dataclasses import dataclass
from threading import Lock


@dataclass
class SessionUsage:
    created_at: float
    last_seen_at: float
    analyze_requests: int


_lock = Lock()
_usage: dict[str, SessionUsage] = {}


def touch_session(session_id: str) -> SessionUsage:
    now = time.time()
    with _lock:
        existing = _usage.get(session_id)
        if existing is None:
            existing = SessionUsage(created_at=now, last_seen_at=now, analyze_requests=0)
            _usage[session_id] = existing
        else:
            existing.last_seen_at = now
        return existing


def increment_analyze(session_id: str) -> SessionUsage:
    now = time.time()
    with _lock:
        existing = _usage.get(session_id)
        if existing is None:
            existing = SessionUsage(created_at=now, last_seen_at=now, analyze_requests=1)
            _usage[session_id] = existing
            return existing
        existing.last_seen_at = now
        existing.analyze_requests += 1
        return existing
