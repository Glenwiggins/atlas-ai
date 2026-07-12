def apply_risk(portfolio, capital=10000):

    approved = []


    MAX_POSITION = 0.25   # max 25% per stock
    MIN_CASH = 0.10       # keep 10% cash


    max_allocation = capital * MAX_POSITION
    reserve = capital * MIN_CASH


    available_capital = capital - reserve


    for stock in portfolio:

        allocation = stock["allocation"]


        # confidence adjustment
        confidence_multiplier = stock["confidence"] / 100


        # limit position size
        allocation = min(
            allocation * confidence_multiplier,
            max_allocation
        )


        shares = round(
            allocation / stock["price"],
            3
        )


        if allocation > 0:

            approved.append({

                "symbol": stock["symbol"],

                "signal": stock["signal"],

                "confidence": stock["confidence"],

                "price": stock["price"],

                "allocation": round(
                    allocation,
                    2
                ),

                "shares": shares

            })


    return approved



if __name__ == "__main__":


    test = [

        {
            "symbol":"AAPL",
            "signal":"BUY",
            "confidence":77.78,
            "price":315.32,
            "allocation":10000
        }

    ]


    print(
        apply_risk(
            test,
            10000
        )
    )