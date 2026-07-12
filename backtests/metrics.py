import numpy as np


def calculate_metrics(data, trades=None):

    # Accept dataframe or list
    if hasattr(data, "columns"):

        if "Portfolio" in data.columns:
            portfolio = data["Portfolio"].values

        elif "Value" in data.columns:
            portfolio = data["Value"].values

        else:
            portfolio = data.iloc[:, -1].values

    else:
        portfolio = np.array(data)


    if len(portfolio) < 2:
        return {
            "return": 0,
            "sharpe": 0,
            "drawdown": 0
        }


    start = portfolio[0]
    end = portfolio[-1]


    # Total return
    total_return = (
        (end - start) / start
    ) * 100


    # Daily returns
    returns = np.diff(portfolio) / portfolio[:-1]


    # Sharpe
    if np.std(returns) != 0:
        sharpe = (
            np.mean(returns)
            /
            np.std(returns)
        ) * np.sqrt(252)
    else:
        sharpe = 0


    # Drawdown
    peak = np.maximum.accumulate(portfolio)

    drawdown = (
        (portfolio - peak)
        /
        peak
    )

    max_drawdown = np.min(drawdown) * 100


    return {
        "return": total_return,
        "sharpe": sharpe,
        "drawdown": max_drawdown
    }