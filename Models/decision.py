# models/decision.py

from dataclasses import dataclass

@dataclass
class TradeDecision:
    decision: str
    reason: str