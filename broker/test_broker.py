class Broker:

    def __init__(self, cash=10000):

        self.cash = cash
        self.positions = {}



    def buy(self, symbol, shares, price):

        cost = shares * price


        if cost > self.cash:

            return {
                "status": "FAILED",
                "reason": "Not enough cash"
            }


        self.cash -= cost


        self.positions[symbol] = (
            self.positions.get(symbol, 0)
            + shares
        )


        return {

            "status": "FILLED",
            "action": "BUY",
            "symbol": symbol,
            "shares": shares

        }




    def sell(self, symbol, shares, price):

        if symbol not in self.positions:

            return {

                "status": "FAILED",
                "reason": "No position"

            }


        owned = self.positions[symbol]


        shares = min(
            shares,
            owned
        )


        value = shares * price


        self.cash += value


        self.positions[symbol] -= shares


        if self.positions[symbol] <= 0:

            del self.positions[symbol]


        return {

            "status": "FILLED",
            "action": "SELL",
            "symbol": symbol,
            "shares": shares

        }




    def account(self):

        return {

            "cash": round(self.cash,2),

            "positions": self.positions

        }