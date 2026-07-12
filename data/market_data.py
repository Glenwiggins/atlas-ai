import yfinance as yf


def get_stock_data(ticker, period="1y"):
    """
    Download historical stock market data
    
    Parameters:
        ticker (str): Stock symbol e.g. AAPL
        period (str): Data length e.g. 1mo, 1y, 5y
    
    Returns:
        pandas DataFrame
    """

    try:
        stock = yf.Ticker(ticker)

        data = stock.history(
            period=period,
            interval="1d",
            auto_adjust=True
        )

        data.dropna(inplace=True)

        if data.empty:
            raise ValueError(f"No data found for {ticker}")

        return data

    except Exception as e:
        print(f"Error downloading {ticker} data: {e}")
        return None


if __name__ == "__main__":

    apple = get_stock_data("AAPL", "1y")

    if apple is not None:
        print(apple.head())

        print("\nData points:", len(apple))

        print("\nLatest price:")
        print(apple["Close"].iloc[-1])