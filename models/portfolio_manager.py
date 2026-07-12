from models.position_sizing import calculate_position_size


def build_portfolio(signals, capital=10000):

    portfolio = []


    # Only buy signals
    buys = [
        stock for stock in signals
        if stock["signal"] == "BUY"
    ]


    if not buys:
        return portfolio


    # Split capital between buy opportunities
    allocation = capital / len(buys)


    for stock in buys:

        # leave 0.1% cash buffer for rounding/slippage
        safe_allocation = allocation * 0.999


        shares = round(
            safe_allocation / stock["price"],
            3
        )


        portfolio.append({

            "symbol": stock["symbol"],

            "signal": stock["signal"],

            "confidence": stock["confidence"],

            "price": stock["price"],

            "allocation": round(
                safe_allocation,
                2
            ),

            "shares": shares

        })


    return portfolio



if __name__ == "__main__":

    test_signals = [
        {
            "symbol": "AAPL",
            "signal": "BUY",
            "confidence": 77.78,
            "price": 315.32
        },
        {
            "symbol": "AMD",
            "signal": "HOLD",
            "confidence": 66.67,
            "price": 557.89
        }
    ]


    result = build_portfolio(
        test_signals,
        10000
    )


    for item in result:
        print(item)