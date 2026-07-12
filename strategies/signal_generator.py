import pandas as pd

from strategies.indicators import add_indicators


def generate_signal(data):

    data = add_indicators(data)

    latest = data.iloc[-1]


    price = float(latest["Close"])

    score = 0
    reasons = []


    # -------------------------
    # Trend structure
    # -------------------------

    if (
        latest["SMA_20"] >
        latest["SMA_50"]
        and
        latest["SMA_50"] >
        latest["SMA_200"]
    ):
        score += 3
        reasons.append("Strong uptrend")

    elif latest["SMA_20"] > latest["SMA_50"]:
        score += 1
        reasons.append("Short trend positive")



    # -------------------------
    # Long term trend
    # -------------------------

    if price > latest["SMA_200"]:
        score += 2
        reasons.append("Above SMA200")



    # -------------------------
    # RSI
    # -------------------------

    rsi = latest["RSI"]


    if 40 < rsi < 65:
        score += 1
        reasons.append("Healthy RSI")

    elif rsi < 30:
        score += 2
        reasons.append("Oversold")

    elif rsi > 75:
        score -= 1
        reasons.append("Overbought")



    # -------------------------
    # MACD
    # -------------------------

    if latest["MACD"] > latest["MACD_signal"]:
        score += 1
        reasons.append("MACD bullish")



    # -------------------------
    # ADX
    # -------------------------

    if latest["ADX"] > 25:
        score += 1
        reasons.append("Strong trend")



    # -------------------------
    # Decision
    # -------------------------

    if score >= 7:
        signal = "BUY"

    elif score <= 3:
        signal = "SELL"

    else:
        signal = "HOLD"



    confidence = min(
        round((score / 9) * 100, 2),
        100
    )


    return {

        "signal": signal,

        "score": score,

        "confidence": confidence,

        "price": price,

        "RSI": float(rsi),

        "MACD": float(latest["MACD"]),

        "ADX": float(latest["ADX"]),

        "reasons": reasons

    }



if __name__ == "__main__":

    import yfinance as yf


    data = yf.download(
        "AAPL",
        period="5y",
        auto_adjust=True
    )


    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)


    print(
        generate_signal(data)
    )