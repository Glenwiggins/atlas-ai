import ta


def add_advanced_indicators(data):

    # Moving averages
    data["SMA_20"] = data["Close"].rolling(20).mean()
    data["SMA_50"] = data["Close"].rolling(50).mean()
    data["SMA_200"] = data["Close"].rolling(200).mean()

    # RSI
    data["RSI"] = ta.momentum.RSIIndicator(
        data["Close"],
        window=14
    ).rsi()

    # MACD
    macd = ta.trend.MACD(
        data["Close"]
    )

    data["MACD"] = macd.macd()
    data["MACD_SIGNAL"] = macd.macd_signal()

    # Bollinger Bands
    bollinger = ta.volatility.BollingerBands(
        data["Close"],
        window=20,
        window_dev=2
    )

    data["BB_HIGH"] = bollinger.bollinger_hband()
    data["BB_LOW"] = bollinger.bollinger_lband()

    # ATR volatility
    atr = ta.volatility.AverageTrueRange(
        high=data["High"],
        low=data["Low"],
        close=data["Close"],
        window=14
    )

    data["ATR"] = atr.average_true_range()

    # ADX trend strength
    adx = ta.trend.ADXIndicator(
        high=data["High"],
        low=data["Low"],
        close=data["Close"],
        window=14
    )

    data["ADX"] = adx.adx()

    # Volume average
    data["VOLUME_AVG"] = (
        data["Volume"]
        .rolling(20)
        .mean()
    )

    data["VOLUME_CONFIRM"] = (
        data["Volume"] > data["VOLUME_AVG"]
    )

    data.dropna(inplace=True)

    return data