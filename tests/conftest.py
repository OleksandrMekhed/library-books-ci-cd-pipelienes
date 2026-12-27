import os
from pathlib import Path

import pytest

os.environ["DB_HOST"] = "127.0.0.1"
os.environ["DB_PORT"] = "3308"
os.environ["MYSQL_DATABASE"] = "library_test"
os.environ["MYSQL_USER"] = "test"
os.environ["MYSQL_PASSWORD"] = "test"

from app.db import execute_write
from app.library import Library

SCHEMA_FILE = Path(__file__).resolve().parents[1] / "sql" / "init" / "01_schema.sql"


@pytest.fixture(scope="session", autouse=True)
def create_schema():

    execute_write("DROP TABLE IF EXISTS books")
    execute_write(SCHEMA_FILE.read_text(encoding="utf-8"))


@pytest.fixture
def library() -> Library:

    execute_write("TRUNCATE TABLE books")
    return Library()


@pytest.fixture
def book_id(library) -> int:
    return library.add_book("Test Book", "Test Author", 2000)
