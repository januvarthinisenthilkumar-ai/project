# services/validation_service.py

def validate_trade(trade):

    if trade.quantity <= 0:
        return False

    if trade.price <= 0:
        return False

    if trade.action not in ["Buy", "Sell"]:
        return False

    return True