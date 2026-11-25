# utils/portfolio_utils.py

def get_holding_quantity(portfolio, security_id):

    holdings = portfolio.current_holdings

    if security_id in holdings:
        return holdings[security_id]["quantity"]

    return 0