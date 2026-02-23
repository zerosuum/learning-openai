from pydantic import BaseModel, Field
from typing import List
from enum import Enum

class StrengthLevel(str, Enum):
    very_weak = "very_weak"
    weak = "weak"
    medium = "medium"
    strong = "strong"


class RiskLevel(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class AttackType(str, Enum):
    brute_force = "brute_force"
    dictionary_attack = "dictionary_attack"


class PasswordAnalysis(BaseModel):
    strength_level: StrengthLevel
    entropy_score: float
    estimated_crack_time: str
    attack_type: AttackType
    risk_level: RiskLevel
    recommendations: List[str]
    explanation: str