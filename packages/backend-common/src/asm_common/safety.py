from dataclasses import dataclass
from datetime import UTC, datetime
from ipaddress import ip_address, ip_network
from urllib.parse import urlparse


@dataclass(frozen=True)
class SafetyDecision:
    allowed: bool
    reason: str


def normalize_target(target: str) -> str:
    parsed = urlparse(target if "://" in target else f"//{target}")
    return parsed.hostname or target


def target_in_allowlist(target: str, allowlist: list[str]) -> bool:
    normalized = normalize_target(target)
    for allowed in allowlist:
        entry = allowed.strip().lower()
        if not entry:
            continue
        if entry.startswith("*.") and normalized.endswith(entry[1:]):
            return True
        if entry == normalized.lower():
            return True
        try:
            if ip_address(normalized) in ip_network(entry, strict=False):
                return True
        except ValueError:
            continue
    return False


def evaluate_execution_safety(
    target: str,
    allowlist: list[str],
    approved: bool,
    approval_reference: str | None,
) -> SafetyDecision:
    if not approved or not approval_reference:
        return SafetyDecision(False, "approval_required")
    if not target_in_allowlist(target, allowlist):
        return SafetyDecision(False, "target_not_allowlisted")
    return SafetyDecision(True, "allowed")


class InMemoryRateLimiter:
    def __init__(self) -> None:
        self._last_seen: dict[str, datetime] = {}

    def allow(self, key: str, min_interval_seconds: int) -> SafetyDecision:
        now = datetime.now(UTC)
        previous = self._last_seen.get(key)
        if previous and (now - previous).total_seconds() < min_interval_seconds:
            return SafetyDecision(False, "rate_limited")
        self._last_seen[key] = now
        return SafetyDecision(True, "allowed")

