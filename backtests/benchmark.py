import pandas as pd
import matplotlib.pyplot as plt

from data.market_data import get_stock_data
from strategies.indicators import add_indicators
from backtests.backtester import run_backtest
from backtests.config import INITIAL_BALANCE


def buy_and_hold(ticker="AAPL", period="5y"):

    data = get_stock_data(ticker, period)

    start_price = float(data.iloc[0]["Close"])
    end_price = float(data.iloc[-1]["Close"])

    shares = INITIAL_BALANCE / start_price

    final_value = shares * end_price

    return final_value



def run_benchmark(ticker="AAPL", period="5y"):

    print("\n========== ATLAS AI VS BUY & HOLD ==========\n")


    # Run AI strategy
    result = run_backtest(ticker, period)

    atlas_value = result["final_value"]


    # Buy and hold
    buy_hold_value = buy_and_hold(ticker, period)


    atlas_return = (
        (atlas_value / INITIAL_BALANCE) - 1
    ) * 100


    hold_return = (
        (buy_hold_value / INITIAL_BALANCE) - 1
    ) * 100



    print("\n========== COMPARISON ==========\n")

    print(f"Starting Balance: ${INITIAL_BALANCE}")

    print(
        f"Atlas AI Final Value: ${atlas_value:.2f}"
    )

    print(
        f"Buy & Hold Final Value: ${buy_hold_value:.2f}"
    )


    print("\nReturns:")

    print(
        f"Atlas AI Return: {atlas_return:.2f}%"
    )

    print(
        f"Buy & Hold Return: {hold_return:.2f}%"
    )


    if atlas_return > hold_return:
        print("\nWinner: Atlas AI 🟢")

    else:
        print("\nWinner: Buy & Hold 🔵")



if __name__ == "__main__":

    run_benchmark("AAPL", "5y")