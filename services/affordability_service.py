# services/affordability_service.py

def has_sufficient_cash(trade, portfolio):

    trade_cost = trade.quantity * trade.price

    return trade_cost <= portfolio.cash_balance