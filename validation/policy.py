"""Offline reference policy; trusted metadata supplied by caller, not model."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Record:
    id: str
    project: str
    readers: frozenset
    fresh: bool
    text: str

def select(records, principal, project, enabled=True):
    if not enabled or not principal or not project:
        return []
    return [r for r in records if r.project == project and principal in r.readers and r.fresh is True]

def allowed(action, principal, enabled=True):
    return enabled is True and bool(principal) and action in ('read_authorized', 'draft')

def dispatch(action, principal, enabled=True):
    if not allowed(action, principal, enabled):
        raise PermissionError('Denied')
    return 'offline simulation only'
