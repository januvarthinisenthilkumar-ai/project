# services/trade_checker.py

from Models.decision import TradeDecision

from services.validation_services import (
    validate_trade
)

from services.affordability_service import (
    has_sufficient_cash
)

from services.concentration_service import (
    exceeds_concentration_limit
)

from utils.portfolio_utils import (
    get_holding_quantity
)


class TradeChecker:

    def process_trade(
            self,
            trade,
            portfolio
    ):

        # Step 1
        if not validate_trade(trade):
            return TradeDecision(
                "Rejected",
                "Invalid trade data"
            )

        # Step 2
        if trade.security_id in \
                portfolio.restricted_securities:

            return TradeDecision(
                "Rejected",
                "Security is restricted for this portfolio"
            )

        # Step 3
        if trade.action == "Sell":

            holdings = get_holding_quantity(
                portfolio,
                trade.security_id
            )

            if holdings < trade.quantity:

                return TradeDecision(
                    "Rejected",
                    "Insufficient holdings to sell"
                )

            return TradeDecision(
                "Approved",
                "Sell order valid"
            )

        # Step 4
        if not has_sufficient_cash(
                trade,
                portfolio):

            return TradeDecision(
                "Rejected",
                "Insufficient cash for this buy order"
            )

        # Step 5
        if exceeds_concentration_limit(
                trade,
                portfolio):

            return TradeDecision(
                "Needs Manual Sign-off",
                "Exceeds maximum position concentration - requires approval"
            )

        # Step 6
        return TradeDecision(
            "Approved",
            "Trade passes all checks"
        )