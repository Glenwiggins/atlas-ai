# backtests/backtester.py

import yfinance as yf
import pandas as pd
import numpy as np

from strategies.signal_generator import generate_signal
from models.regime import market_regime
from models.position_sizing import calculate_position_size


START_BALANCE = 10000
SYMBOL = "AAPL"


def calculate_metrics(values):

    returns = values.pct_change().dropna()

    total_return = (
        values.iloc[-1] / values.iloc[0] - 1
    ) * 100

    sharpe = 0

    if returns.std() != 0:
        sharpe = (
            returns.mean()
            /
            returns.std()
        ) * np.sqrt(252)


    running_max = values.cummax()

    drawdown = (
        values - running_max
    ) / running_max

    max_drawdown = drawdown.min() * 100


    return {
        "return": total_return,
        "sharpe": sharpe,
        "drawdown": max_drawdown
    }



def run_backtest(
        symbol="AAPL",
        start="2022-01-01",
        end="2026-07-01"
):

    print("\n========== ATLAS AI BACKTEST ==========\n")


    regime = market_regime()

    print("Market Regime:")
    print(regime)


    data = yf.download(
        symbol,
        start=start,
        end=end,
        auto_adjust=True
    )


    # fix yfinance multi index
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)


    data.dropna(inplace=True)


    cash = START_BALANCE
    shares = 0

    portfolio_values = []

    trades = []


    for i in range(250, len(data)):


        current = data.iloc[:i+1].copy()


        price = float(
            current["Close"].iloc[-1]
        )


        signal = generate_signal(current)


        # current portfolio value
        portfolio_value = (
            cash +
            shares * price
        )


        portfolio_values.append(
            portfolio_value
        )


        # =====================
        # BUY LOGIC
        # =====================

        if (
            signal["signal"] == "BUY"
            and shares == 0
            and regime["allow_trades"]
        ):


            allocation = calculate_position_size(
                signal["confidence"],
                regime["risk_multiplier"]
            )


            investment = (
                cash * allocation
            )


            shares = investment / price

            cash -= investment


            trades.append(
                {
                    "date": data.index[i],
                    "action": "BUY",
                    "price": price,
                    "confidence": signal["confidence"],
                    "allocation": allocation
                }
            )



        # =====================
        # SELL LOGIC
        # =====================

        elif (
            signal["signal"] == "SELL"
            and shares > 0
        ):


            cash += shares * price

            shares = 0


            trades.append(
                {
                    "date": data.index[i],
                    "action": "SELL",
                    "price": price
                }
            )


    # final value

    final_price = float(
        data["Close"].iloc[-1]
    )


    final_value = (
        cash +
        shares * final_price
    )


    portfolio_values.append(
        final_value
    )


    values = pd.Series(
        portfolio_values
    )


    metrics = calculate_metrics(
        values
    )


    print("\n")
    print(
        f"Starting Balance: {START_BALANCE}"
    )

    print(
        f"Final Value: {final_value:.2f}"
    )

    print(
        f"Return %: {(final_value / START_BALANCE - 1)*100:.2f}"
    )


    print("\nPerformance:")

    print(
        f"Total Return %: {metrics['return']:.2f}"
    )

    print(
        f"Sharpe Ratio: {metrics['sharpe']:.2f}"
    )

    print(
        f"Max Drawdown %: {metrics['drawdown']:.2f}"
    )


    print("\nTrades:", len(trades))


    print("\nTrade History:")

    for trade in trades:
        print(trade)



if __name__ == "__main__":

    run_backtest()