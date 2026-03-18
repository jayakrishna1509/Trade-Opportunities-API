from slowapi import Limiter
from slowapi.util import get_remote_address

def _rate_limit_key(request):
    session = getattr(request, "session", None)
    if isinstance(session, dict):
        session_id = session.get("session_id")
        if session_id:
            return f"session:{session_id}"
    return f"ip:{get_remote_address(request)}"


limiter = Limiter(key_func=_rate_limit_key)