from enum import Enum
from dataclasses import dataclass, field
from typing import List, Literal


# --- Enums ---
class View(Enum):
    DASHBOARD = "DASHBOARD"
    NEWS_SCANNER = "NEWS_SCANNER"
    CYBER_MONITOR = "CYBER_MONITOR"
    MEDIA_FORENSICS = "MEDIA_FORENSICS"
    DATA_FORENSICS = "DATA_FORENSICS"
    ADMIN_LOGS = "ADMIN_LOGS"
    TEAM = "TEAM"
    PROFILE = "PROFILE"


class ThreatLevel(Enum):
    SAFE = "Safe"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


# --- Data Classes ---
@dataclass
class NewsAnalysisResult:
    credibility_score: float  # 0 to 100
    verdict: str  # "Credible", "Misleading", "Fake News"
    summary: str
    reasoning: str
    sources: List[str]


@dataclass
class NetworkLog:
    id: str
    timestamp: str
    source_ip: str
    dest_ip: str
    protocol: Literal["TCP", "UDP", "ICMP", "HTTP"]
    packet_size: int
    flags: str


@dataclass
class CyberAnalysisResult:
    threat_level: ThreatLevel
    anomalies_detected: List[str]  # List of Log IDs
    analysis_report: str
    recommended_action: str


@dataclass
class MediaAnalysisResult:
    is_ai_generated: bool
    confidence_score: float  # 0-100
    artifacts_found: List[str]
    analysis: str


@dataclass
class HistoryItem:
    id: str
    date: str
    type: Literal["NEWS", "CYBER", "MEDIA", "DATA"]
    summary: str
    result: str  # e.g., "Critical" or "85% Credible"


@dataclass
class AccessLog:
    id: str
    user_id: str
    user_name: str
    timestamp: str
    method: Literal["PASSWORD", "FACE_ID"]
    status: Literal["SUCCESS", "FAILED"]


@dataclass
class User:
    id: str
    name: str
    email: str
    role: Literal["ADMIN", "AGENT"]  # First user is ADMIN
    has_face_id: bool
    history: List[HistoryItem] = field(default_factory=list)