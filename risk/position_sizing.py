def calculate_position_size(
    score,
    cash,
    price
):

    if score >= 9:
        allocation = 1.0

    elif score >= 7:
        allocation = 0.75

    elif score >= 5:
        allocation = 0.50

    else:
        allocation = 0


    investment = cash * allocation

    shares = int(
        investment / price
    )

    return {
        "allocation": allocation,
        "shares": shares,
        "investment": shares * price
    }