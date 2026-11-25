# models/portfolio.py

from dataclasses import dataclass

@dataclass
class Holding:
    security_id: str
    quantity: int
    market_price: float


@dataclass
class Portfolio:
    portfolio_id: str
    cash_balance: float
    restricted_securities: list
    max_position_pct: float
    current_holdings: dict