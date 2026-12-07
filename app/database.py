"""Database access (SQLite)."""

import sqlite3

from app import config


def get_connection(path=None):
    conn = sqlite3.connect(path or config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS products ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, category TEXT, supplier TEXT, "
        "price REAL, quantity INTEGER)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "username TEXT UNIQUE, password_hash TEXT)"
    )
    conn.commit()


def add_product(conn, name, category, supplier, price, quantity):
    # Good example: values are passed separately ("?" placeholders).
    cur = conn.execute(
        "INSERT INTO products (name, category, supplier, price, quantity) "
        "VALUES (?, ?, ?, ?, ?)",
        (name, category, supplier, price, quantity),
    )
    conn.commit()
    return cur.lastrowid


def list_products(conn):
    rows = conn.execute("SELECT * FROM products").fetchall()
    return [dict(r) for r in rows]


def get_product(conn, product_id):
    row = conn.execute(
        "SELECT * FROM products WHERE id = ?", (product_id,)
    ).fetchone()
    return dict(row) if row else None


def find_products_by_name(conn, name):
    # PLANTED ISSUE: the search text is glued straight into the SQL.
    # Typing  ' OR '1'='1  as the name returns every product (SQL injection).
    query = "SELECT * FROM products WHERE name LIKE '%" + name + "%'"
    rows = conn.execute(query).fetchall()
    return [dict(r) for r in rows]


def delete_product(conn, product_id):
    # PLANTED ISSUE: same problem, built with % formatting.
    query = "DELETE FROM products WHERE id = %s" % product_id
    conn.execute(query)
    conn.commit()


def safe_close(conn):
    # PLANTED BUG: "return" inside "finally" always wins,
    # so this function always returns False and hides any error.
    try:
        conn.close()
        return True
    finally:
        return False
