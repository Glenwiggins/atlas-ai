# strategies/indicators.py

import pandas as pd
from ta.trend import SMAIndicator, MACD, ADXIndicator
from ta.momentum import RSIIndicator


def add_indicators(data):

    data = data.copy()


    # Fix yfinance multi-index
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)


    # Moving averages
    data["SMA_20"] = (
        SMAIndicator(
            close=data["Close"],
            window=20
        )
        .sma_indicator()
    )


    data["SMA_50"] = (
        SMAIndicator(
            close=data["Close"],
            window=50
        )
        .sma_indicator()
    )


    data["SMA_200"] = (
        SMAIndicator(
            close=data["Close"],
            window=200
        )
        .sma_indicator()
    )


    # RSI
    data["RSI"] = (
        RSIIndicator(
            close=data["Close"],
            window=14
        )
        .rsi()
    )


    # MACD
    macd = MACD(
        close=data["Close"]
    )

    data["MACD"] = macd.macd()

    data["MACD_signal"] = (
        macd.macd_signal()
    )


    # ADX
    adx = ADXIndicator(
        high=data["High"],
        low=data["Low"],
        close=data["Close"],
        window=14
    )

    data["ADX"] = (
        adx.adx()
    )


    return data