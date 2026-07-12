from models.scanner import scan_market
from models.portfolio_manager import build_portfolio
from risk.risk_manager import apply_risk
from broker.alpaca_broker import Broker


def run_agent():

    print("\n===== ATLAS AI TRADING AGENT =====\n")

    # =========================
    # 1. MARKET SCAN
    # =========================

    signals = scan_market()

    print("\nSignals:")

    for s in signals:
        print(s)

    # =========================
    # 2. BUILD PORTFOLIO
    # =========================

    portfolio = build_portfolio(signals)

    print("\nBefore Risk:")

    for p in portfolio:
        print(p)

    # =========================
    # 3. RISK MANAGEMENT
    # =========================

    approved = apply_risk(
        portfolio,
        capital=10000
    )

    print("\nAfter Risk:")

    for p in approved:
        print(p)

    # =========================
    # 4. EXECUTE TRADES
    # =========================

    broker = Broker()

    print("\nExecuting:")

    current_positions = broker.account()["positions"]

    for trade in approved:

        symbol = trade["symbol"]
        signal = trade["signal"]
        shares = trade["shares"]
        price = trade["price"]

        # BUY
        if signal == "BUY":

            if symbol in current_positions:
                print(f"HOLD {symbol}: already owned")
                continue

            result = broker.buy(
                symbol,
                shares,
                price
            )

            print(result)

        # SELL
        elif signal == "SELL":

            if symbol not in current_positions:
                print(f"SKIP SELL {symbol}: not owned")
                continue

            result = broker.sell(
                symbol,
                current_positions[symbol],
                price
            )

            print(result)

        # HOLD
        else:

            print(f"HOLD {symbol}")

    # =========================
    # 5. ACCOUNT
    # =========================

    print("\nAccount:")

    print(broker.account())


if __name__ == "__main__":

    run_agent()