from database.portfolio_db import *


create_tables()


print("Cash:")
print(get_cash())


print("\nPositions:")
print(get_positions())


add_position(
    "AAPL",
    7.928
)


record_trade(
    "AAPL",
    "BUY",
    7.928,
    315.32
)


print("\nAfter trade:")
print(get_positions())