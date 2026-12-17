import os

import psycopg
from psycopg.rows import dict_row

conn = psycopg.connect(os.environ["DATABASE_URL"], autocommit=True)


def get_order(order_id: str) -> dict:
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute("select * from orders where id = %s", (order_id,))
        return cur.fetchone()


def get_customer(customer_id: str) -> dict:
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute("select * from customers where id = %s", (customer_id,))
        return cur.fetchone()


def mark_shipped(order_id: str, tracking_number: str) -> None:
    conn.execute(
        "update orders set status = 'shipped', shipped_at = now(), tracking_number = %s where id = %s",
        (tracking_number, order_id),
    )
