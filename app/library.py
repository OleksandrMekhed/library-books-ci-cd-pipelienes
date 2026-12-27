from dataclasses import dataclass
from datetime import datetime
from typing import Any

from mysql.connector import IntegrityError

from app.db import execute_write, fetch_all, fetch_one


@dataclass
class Book:
    book_id: int
    title: str
    author: str
    year: int
    is_available: bool
    created_at: datetime

    @classmethod
    def from_row(cls, row: dict[str, Any]) -> "Book":
        return cls(
            book_id=row["book_id"],
            title=row["title"],
            author=row["author"],
            year=row["year"],
            is_available=bool(row["is_available"]),
            created_at=row["created_at"],
        )


class Library:
    def add_book(self, title: str, author: str, year: int) -> int:
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        author = author.strip()
        if not author:
            raise ValueError("Author cannot be empty")
        if not 0 <= year <= 2100:
            raise ValueError("Year must be between 0 and 2100")

        try:
            book_id = execute_write(
                "INSERT INTO books (title, author, year) VALUES (%s, %s, %s)",
                (title, author, year),
            )
            return book_id
        except IntegrityError as error:
            raise ValueError("Book already exists") from error

    def list_books(self) -> list[Book]:
        rows = fetch_all("SELECT * FROM books ORDER BY book_id ASC ")
        return [Book.from_row(row) for row in rows]

    def get_book(self, book_id: int) -> Book | None:
        row = fetch_one("SELECT * FROM books WHERE book_id = %s", (book_id,))
        if row is None:
            return None
        return Book.from_row(row)

    def find_books(self, text: str) -> list[Book]:
        text = text.strip()
        if not text:
            raise ValueError("Text cannot be empty")
        pattern = f"%{text}%"
        rows = fetch_all(
            "SELECT * FROM books WHERE title LIKE %s OR author LIKE %s ORDER BY book_id",
            (pattern, pattern),
        )
        return [Book.from_row(row) for row in rows]

    def borrow_book(self, book_id: int) -> bool:
        updated = execute_write(
            """
            UPDATE books
            SET is_available = FALSE
            WHERE book_id = %s
            AND is_available = TRUE
            """,
            (book_id,),
        )
        return updated == 1

    def return_book(self, book_id: int) -> bool:
        updated = execute_write(
            """
            UPDATE books
            SET is_available = TRUE
            WHERE book_id = %s
            AND is_available = FALSE    
            """,
            (book_id,),
        )
        return updated == 1

    def delete_book(self, book_id: int) -> bool:
        deleted = execute_write(
            """
            DELETE FROM books 
            WHERE book_id = %s 
              AND is_available = TRUE
            """,
            (book_id,),
        )
        return deleted == 1
