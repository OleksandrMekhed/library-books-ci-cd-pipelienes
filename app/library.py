from dataclasses import dataclass
from datetime import datetime
from typing import Any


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
