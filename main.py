from pathlib import Path
import json

import pandas as pd

from Models.portfolio import Portfolio
from Models.trade import Trade
from services.tradechecker import TradeChecker


BASE_DIR = Path(__file__).resolve().parent

with (BASE_DIR / "portfolios.json").open(encoding="utf-8") as file:
    portfolios_data = json.load(file)

trades_df = pd.read_csv(BASE_DIR / "trades_test.csv")
checker = TradeChecker()

results = []

for _, row in trades_df.iterrows():
    trade = Trade(
        portfolio_id=row["portfolio_id"],
        security_id=row["security_id"],
        action=row["action"],
        quantity=row["quantity"],
        price=row["price"],
        security_type=row["security_type"],
    )

    portfolio_data = portfolios_data.get(trade.portfolio_id)
    if portfolio_data is None:
        decision = {
            "decision": "Rejected",
            "reason": f"Portfolio {trade.portfolio_id} was not found",
        }
    else:
        portfolio = Portfolio(
            portfolio_id=trade.portfolio_id,
            cash_balance=portfolio_data["cash_balance"],
            restricted_securities=portfolio_data["restricted_securities"],
            max_position_pct=portfolio_data["max_position_pct"],
            current_holdings=portfolio_data["current_holdings"],
        )
        decision = checker.process_trade(trade, portfolio).__dict__

    results.append(
        {
            "portfolio_id": trade.portfolio_id,
            "security_id": trade.security_id,
            "action": trade.action,
            "quantity": trade.quantity,
            "price": trade.price,
            **decision,
        }
    )

output = pd.DataFrame(results)
output_path = BASE_DIR / "output" / "trade_results.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)
output.to_csv(output_path, index=False)

print(f"Total trades loaded: {len(trades_df)}")
print("Results generated:")
print(output.to_string(index=False))
print(f"\nCSV written to: {output_path}")
