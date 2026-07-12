import sqlite3
from datetime import datetime


DB = "database/atlas.db"



def connect():

    return sqlite3.connect(DB)



def create_tables():

    conn = connect()
    cur = conn.cursor()


    cur.execute("""
    CREATE TABLE IF NOT EXISTS account (

        id INTEGER PRIMARY KEY,
        cash REAL

    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS positions (

        symbol TEXT PRIMARY KEY,
        shares REAL

    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS trades (

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        symbol TEXT,
        action TEXT,
        shares REAL,
        price REAL

    )
    """)


    # starting account

    cur.execute("""
    INSERT OR IGNORE INTO account
    (id,cash)
    VALUES
    (1,10000)
    """)


    conn.commit()
    conn.close()



def get_cash():

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT cash FROM account WHERE id=1"
    )

    cash = cur.fetchone()[0]

    conn.close()

    return cash



def update_cash(amount):

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE account
        SET cash=?
        WHERE id=1
        """,
        (amount,)
    )

    conn.commit()
    conn.close()



def add_position(symbol, shares):

    conn = connect()
    cur = conn.cursor()


    cur.execute(
        """
        INSERT INTO positions(symbol,shares)
        VALUES (?,?)
        ON CONFLICT(symbol)
        DO UPDATE SET shares=shares+?
        """,
        (
            symbol,
            shares,
            shares
        )
    )


    conn.commit()
    conn.close()



def get_positions():

    conn = connect()
    cur = conn.cursor()


    cur.execute(
        "SELECT symbol,shares FROM positions"
    )


    data = cur.fetchall()


    conn.close()


    return dict(data)



def record_trade(
        symbol,
        action,
        shares,
        price
):

    conn = connect()
    cur = conn.cursor()


    cur.execute(
        """
        INSERT INTO trades
        (date,symbol,action,shares,price)

        VALUES (?,?,?,?,?)
        """,
        (
            str(datetime.now()),
            symbol,
            action,
            shares,
            price
        )
    )


    conn.commit()
    conn.close()