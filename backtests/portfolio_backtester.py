import yfinance as yf
import pandas as pd
import numpy as np


from models.portfolio_manager import build_portfolio



STARTING_CASH = 10000


WATCHLIST = [
    "AAPL",
    "AMD",
    "NVDA",
    "AMZN",
    "GOOGL",
    "MSFT",
    "META",
    "AVGO",
    "TSLA"
]



def download_prices():


    prices = {}


    for symbol in WATCHLIST:


        df = yf.download(
            symbol,
            start="2020-01-01",
            end="2026-07-01",
            auto_adjust=True
        )


        if isinstance(
            df.columns,
            pd.MultiIndex
        ):

            df.columns = (
                df.columns
                .get_level_values(0)
            )


        prices[symbol] = df



    return prices





def run_backtest():


    print(
        "\n===== ATLAS AI PORTFOLIO BACKTEST =====\n"
    )


    data = download_prices()



    dates = data["AAPL"].index



    holdings = {}


    trades = []


    portfolio_values = []



    last_month = None





    for i in range(250,len(dates)):


        date = dates[i]



        # ==========================
        # MONTHLY REBALANCE
        # ==========================


        if date.month != last_month:


            last_month = date.month



            target = build_portfolio(
                cash=STARTING_CASH,
                end_date=date
            )



            target_positions = {}



            for stock in target:


                target_positions[
                    stock["symbol"]
                ] = stock["shares"]




            # SELL REMOVED STOCKS


            for symbol in list(holdings.keys()):


                if symbol not in target_positions:


                    trades.append(
                        {
                            "date":date,
                            "action":"SELL",
                            "symbol":symbol,
                            "shares":round(
                                holdings[symbol],
                                3
                            )
                        }
                    )


                    del holdings[symbol]





            # BUY / ADJUST


            for symbol, shares in target_positions.items():


                old = holdings.get(
                    symbol,
                    0
                )


                change = shares - old



                if abs(change) > 0.01:


                    action = (
                        "BUY"
                        if change > 0
                        else
                        "SELL"
                    )


                    trades.append(
                        {
                            "date":date,
                            "action":action,
                            "symbol":symbol,
                            "shares":round(
                                abs(change),
                                3
                            )
                        }
                    )



                    holdings[symbol] = shares





        # ==========================
        # PORTFOLIO VALUE
        # ==========================


        value = 0



        for symbol, shares in holdings.items():


            try:


                price = data[symbol]["Close"].iloc[i]


                if isinstance(price,pd.Series):

                    price = price.iloc[0]



                value += (
                    float(price)
                    *
                    shares
                )


            except:

                pass




        portfolio_values.append(value)






    values = pd.Series(
        portfolio_values,
        index=dates[250:]
    )



    returns = (
        values
        .pct_change()
        .dropna()
    )



    total_return = (
        values.iloc[-1]
        /
        STARTING_CASH
        -
        1
    ) * 100




    sharpe = 0


    if returns.std() != 0:


        sharpe = (
            returns.mean()
            /
            returns.std()
        ) * np.sqrt(252)





    drawdown = (
        values
        /
        values.cummax()
        -
        1
    ).min()*100





    print(
        f"Starting Balance: ${STARTING_CASH}"
    )


    print(
        f"Final Value: ${values.iloc[-1]:.2f}"
    )


    print(
        f"Return: {total_return:.2f}%"
    )


    print(
        f"Sharpe Ratio: {sharpe:.2f}"
    )


    print(
        f"Max Drawdown: {drawdown:.2f}%"
    )



    print(
        f"\nTrades: {len(trades)}"
    )


    print(
        "\nTrade History:"
    )


    for trade in trades[:100]:

        print(trade)




if __name__ == "__main__":

    run_backtest()