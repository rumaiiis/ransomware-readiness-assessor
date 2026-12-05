"""Assessment categories for ransomware readiness evaluation."""

from ransomware_readiness.categories.awareness import AwarenessCategory
from ransomware_readiness.categories.backup import BackupCategory
from ransomware_readiness.categories.endpoint import EndpointCategory
from ransomware_readiness.categories.governance import GovernanceCategory
from ransomware_readiness.categories.identity import IdentityCategory
from ransomware_readiness.categories.incident_response import IncidentResponseCategory
from ransomware_readiness.categories.network import NetworkCategory
from ransomware_readiness.categories.recovery import RecoveryCategory

ALL_CATEGORIES = [
    BackupCategory,
    NetworkCategory,
    EndpointCategory,
    IdentityCategory,
    IncidentResponseCategory,
    RecoveryCategory,
    AwarenessCategory,
    GovernanceCategory,
]

__all__ = [
    "ALL_CATEGORIES",
    "AwarenessCategory",
    "BackupCategory",
    "EndpointCategory",
    "GovernanceCategory",
    "IdentityCategory",
    "IncidentResponseCategory",
    "NetworkCategory",
    "RecoveryCategory",
]
