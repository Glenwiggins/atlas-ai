def calculate_position_size(
    confidence,
    risk_multiplier=1.0
):
    """
    Converts AI confidence into portfolio allocation
    """

    if confidence >= 90:
        allocation = 1.0

    elif confidence >= 80:
        allocation = 0.75

    elif confidence >= 70:
        allocation = 0.50

    elif confidence >= 60:
        allocation = 0.25

    else:
        allocation = 0


    allocation *= risk_multiplier


    # safety cap
    allocation = min(allocation, 1.0)


    return allocation



if __name__ == "__main__":

    for c in [55,65,75,85,95]:

        print(
            c,
            calculate_position_size(c)
        )