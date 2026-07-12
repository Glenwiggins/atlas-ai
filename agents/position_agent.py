from broker.test_broker import Broker


def manage_positions(broker, signals):

    print("\n===== POSITION MANAGER =====")

    account = broker.get_account()

    positions = account["positions"]

    for symbol in list(positions.keys()):

        signal = next(
            (x for x in signals if x["symbol"] == symbol),
            None
        )

        if signal:

            if signal["signal"] == "SELL":

                shares = positions[symbol]

                result = broker.sell(
                    symbol,
                    shares
                )

                print(result)

            else:
                print(
                    f"{symbol}: HOLDING"
                )

    return broker.get_account()