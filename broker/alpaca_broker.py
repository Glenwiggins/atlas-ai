import os
from dotenv import load_dotenv

from alpaca.trading.client import TradingClient
from alpaca.trading.requests import (
    MarketOrderRequest
)
from alpaca.trading.enums import (
    OrderSide,
    TimeInForce
)


load_dotenv()


class Broker:

    def __init__(self):

        self.client = TradingClient(

            os.getenv("ALPACA_API_KEY"),

            os.getenv("ALPACA_SECRET_KEY"),

            paper=True

        )



    # =========================
    # BUY
    # =========================

    def buy(self, symbol, shares, price=None):

        order = MarketOrderRequest(

            symbol=symbol,

            qty=shares,

            side=OrderSide.BUY,

            time_in_force=TimeInForce.DAY

        )


        result = self.client.submit_order(order)


        return {

            "status": "FILLED",

            "action": "BUY",

            "symbol": symbol,

            "shares": shares,

            "order_id": str(result.id)

        }




    # =========================
    # SELL
    # =========================

    def sell(self, symbol, shares, price=None):

        order = MarketOrderRequest(

            symbol=symbol,

            qty=shares,

            side=OrderSide.SELL,

            time_in_force=TimeInForce.DAY

        )


        result = self.client.submit_order(order)


        return {

            "status": "FILLED",

            "action": "SELL",

            "symbol": symbol,

            "shares": shares,

            "order_id": str(result.id)

        }




    # =========================
    # ACCOUNT
    # =========================

    def account(self):

        account = self.client.get_account()


        positions = {}


        for p in self.client.get_all_positions():

            positions[p.symbol] = float(
                p.qty
            )


        return {

            "cash": float(account.cash),

            "portfolio_value": float(
                account.portfolio_value
            ),

            "positions": positions

        }