import yfinance as yf
from strategies.indicators import add_indicators
from strategies.signal_generator import generate_signal

WATCHLIST = [
    "AAPL",
    "AMD",
    "NVDA",
    "AMZN",
    "GOOGL",
    "AVGO",
    "META",
    "MSFT",
    "TSLA"
]


def scan_market():

    results = []

    print("\n===== ATLAS MARKET SCAN =====\n")

    for symbol in WATCHLIST:

        try:
            data = yf.download(
                symbol,
                period="2y",
                interval="1d",
                auto_adjust=True,
                progress=False
            )

            if data.empty:
                continue


            # flatten yfinance columns if needed
            if hasattr(data.columns, "levels"):
                data.columns = data.columns.get_level_values(0)


            data = add_indicators(data)


            signal = generate_signal(data)


            latest = data.iloc[-1]


            results.append({

                "symbol": symbol,
                "signal": signal["signal"],
                "confidence": signal["confidence"],
                "price": float(latest["Close"])

            })


        except Exception as e:

            print(symbol, "FAILED:", e)


    return results



if __name__ == "__main__":

    results = scan_market()


    for r in results:
        print(r)