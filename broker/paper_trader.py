class PaperBroker:

    def __init__(self, cash=10000):
        self.cash = cash
        self.positions = {}
        self.history = []


    def buy(self, symbol, price, shares):

        cost = price * shares

        if cost > self.cash:
            return {
                "status": "FAILED",
                "reason": "Not enough cash"
            }

        self.cash -= cost

        if symbol not in self.positions:
            self.positions[symbol] = 0

        self.positions[symbol] += shares

        self.history.append({
            "action": "BUY",
            "symbol": symbol,
            "shares": shares,
            "price": price
        })

        return {
            "status": "FILLED",
            "symbol": symbol,
            "shares": shares
        }


    def sell(self, symbol, price, shares):

        if symbol not in self.positions:
            return {
                "status": "FAILED",
                "reason": "No position"
            }

        shares = min(
            shares,
            self.positions[symbol]
        )

        self.positions[symbol] -= shares

        self.cash += price * shares


        self.history.append({
            "action": "SELL",
            "symbol": symbol,
            "shares": shares,
            "price": price
        })


        return {
            "status":"FILLED",
            "symbol":symbol,
            "shares":shares
        }


    def account(self):

        return {
            "cash": self.cash,
            "positions": self.positions
        }
