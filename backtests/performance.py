import numpy as np


def calculate_metrics(equity_curve):

    equity = np.array(equity_curve)

    returns = np.diff(equity) / equity[:-1]

    total_return = ((equity[-1] / equity[0]) - 1) * 100

    # Sharpe ratio (daily)
    if len(returns) > 1 and np.std(returns) != 0:
        sharpe = (
            np.mean(returns) /
            np.std(returns)
        ) * np.sqrt(252)
    else:
        sharpe = 0


    # Drawdown
    running_max = np.maximum.accumulate(equity)

    drawdown = (
        equity - running_max
    ) / running_max

    max_drawdown = drawdown.min() * 100


    return {
        "Total Return %": round(total_return, 2),
        "Sharpe Ratio": round(sharpe, 2),
        "Max Drawdown %": round(max_drawdown, 2)
    }


if __name__ == "__main__":
    print("Performance module ready")