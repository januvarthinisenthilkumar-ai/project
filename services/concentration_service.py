# services/concentration_service.py

from utils.portfolio_utils import (
    get_holding_quantity
)

def exceeds_concentration_limit(
        trade,
        portfolio
):

    cost = trade.quantity * trade.price

    post_trade_cash = (
        portfolio.cash_balance - cost
    )

    existing_qty = get_holding_quantity(
        portfolio,
        trade.security_id
    )

    post_trade_qty = (
        existing_qty + trade.quantity
    )

    position_value = (
        post_trade_qty * trade.price
    )

    other_holdings_value = 0

    for security, holding in \
            portfolio.current_holdings.items():

        if security != trade.security_id:

            other_holdings_value += (
                holding["quantity"]
                * holding["market_price"]
            )

    total_portfolio_value = (
        post_trade_cash
        + position_value
        + other_holdings_value
    )

    position_pct = (
        position_value /
        total_portfolio_value
    )

    return (
        position_pct >
        portfolio.max_position_pct
    )