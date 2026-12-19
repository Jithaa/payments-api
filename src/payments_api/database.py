import sqlite3


def get_connection():
    connection = sqlite3.connect("payments.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY,
            debit_account TEXT NOT NULL,
            credit_account TEXT NOT NULL,
            amount REAL NOT NULL CHECK (amount > 0),
            status TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("Table is ready")
