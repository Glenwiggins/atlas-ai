import yfinance as yf
import pandas as pd


def market_regime():

    spy = yf.download(
        "SPY",
        period="5y",
        auto_adjust=True
    )

    # Fix yfinance multi-index columns
    if isinstance(spy.columns, pd.MultiIndex):
        spy.columns = spy.columns.get_level_values(0)


    spy["SMA200"] = (
        spy["Close"]
        .rolling(window=200)
        .mean()
    )

    spy = spy.dropna()


    close = float(spy["Close"].iloc[-1])
    sma200 = float(spy["SMA200"].iloc[-1])


    if close > sma200:

        return {
            "regime": "BULL",
            "allow_trades": True,
            "risk_multiplier": 1.0,
            "SPY": close,
            "SMA200": sma200
        }

    else:

        return {
            "regime": "BEAR",
            "allow_trades": False,
            "risk_multiplier": 0.25,
            "SPY": close,
            "SMA200": sma200
        }


if __name__ == "__main__":
    print(market_regime())