from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum


class ThreatLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RequestStatus(str, Enum):
    ALLOWED = "allowed"
    BLOCKED = "blocked"
    ERROR = "error"


@dataclass
class GuardCheck:
    name: str
    passed: bool
    detail: str


@dataclass
class SecurityEvent:
    timestamp: str
    user_input: str
    status: RequestStatus
    threat_level: ThreatLevel
    response: str
    checks: list[GuardCheck] = field(default_factory=list)
    blocked_reason: str | None = None

    @staticmethod
    def now_iso() -> str:
        return datetime.now(timezone.utc).strftime("%H:%M:%S UTC")
