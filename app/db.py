from contextlib import contextmanager
from typing import Any, Iterator, Sequence

import mysql.connector
from mysql.connector import Error, MySQLConnection

from app.config import get_db_config


@contextmanager
def get_connection() -> Iterator[MySQLConnection]:
    cfg = get_db_config()
    conn = mysql.connector.connect(
        host=cfg.host,
        port=cfg.port,
        database=cfg.database,
        user=cfg.user,
        password=cfg.password,
        charset="utf8mb4",
        collation="utf8mb4_0900_ai_ci",
        autocommit=False,
    )
    try:
        yield conn
    finally:
        if conn.is_connected():
            conn.close()


@contextmanager
def transaction() -> Iterator[MySQLConnection]:
    with get_connection() as conn:
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise


def fetch_all(query: str, params: Sequence[Any] = ()) -> list[dict[str, Any]]:
    with get_connection() as conn:
        with conn.cursor(dictionary=True) as cursor:
            cursor.execute(query, tuple(params))
            return list(cursor.fetchall())


def fetch_one(query: str, params: Sequence[Any] = ()) -> dict[str, Any] | None:
    with get_connection() as conn:
        with conn.cursor(dictionary=True) as cursor:
            cursor.execute(query, tuple(params))
            return cursor.fetchone()


def execute_write(query: str, params: Sequence[Any] = ()) -> int:
    with get_connection() as conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, tuple(params))
                conn.commit()
                return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
        except Error:
            conn.rollback()
            raise


def check_connection() -> tuple[bool, str]:
    try:
        row = fetch_one("SELECT VERSION() AS version, DATABASE() AS db;")
    except Error as exc:
        return False, str(exc)
    if not row:
        return False, "The database did not answer the test query"
    return True, f"MySQL {row['version']}, database {row['db']}"
