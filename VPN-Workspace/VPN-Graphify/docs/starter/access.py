"""Offline exercise. All inputs must come from trusted server-side state."""
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Grant:
    owner: str
    device: str
    expires_at: datetime
    revoked: bool = False


def can_connect(grant: Grant | None, user: str, device: str, now: datetime) -> bool:
    """Deny missing or mismatched identity and ambiguous local timestamps."""
    if grant is None or not user.strip() or not device.strip():
        return False
    if grant.owner != user or grant.device != device or grant.revoked:
        return False
    if now.utcoffset() is None or grant.expires_at.utcoffset() is None:
        return False
    return now < grant.expires_at
