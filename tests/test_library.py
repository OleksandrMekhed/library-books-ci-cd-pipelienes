import pytest


def test_library_starts_empty(library):
    assert library.list_books() == []


def test_add_book_saves_book(library):
    book_id = library.add_book("Harry Potter", "J.K. Rowling", 1997)

    book = library.get_book(book_id)
    assert book is not None
    assert book.title == "Harry Potter"
    assert book.author == "J.K. Rowling"
    assert book.year == 1997


def test_add_book_empty_title_raises(library):
    with pytest.raises(ValueError, match="Title cannot be empty"):
        library.add_book("", "Test Author", 1840)


def test_add_book_empty_author_raises(library):
    with pytest.raises(ValueError, match="Author cannot be empty"):
        library.add_book("Test Book", "", 1840)


def test_add_book_strips_title(library):
    book_id = library.add_book(" Harry Potter ", "J.K. Rowling", 1997)
    book = library.get_book(book_id)
    assert book is not None
    assert book.title == "Harry Potter"


def test_add_book_strips_author(library):
    book_id = library.add_book("Harry Potter", " J.K. Rowling ", 1997)
    book = library.get_book(book_id)
    assert book is not None
    assert book.author == "J.K. Rowling"


def test_new_book_is_available(library):
    book_id = library.add_book("Harry Potter", "J.K. Rowling", 1997)
    book = library.get_book(book_id)
    assert book is not None
    assert book.title == "Harry Potter"
    assert book.author == "J.K. Rowling"
    assert book.year == 1997
    assert book.is_available is True


def test_add_book_title_with_space_raises(library):
    with pytest.raises(ValueError, match="Title cannot be empty"):
        library.add_book("    ", "Test Author", 1840)


def test_add_book_author_with_space_raises(library):
    with pytest.raises(ValueError, match="Author cannot be empty"):
        library.add_book("Test Book", "    ", 1840)


def test_add_book_year_below_zero_raises(library):
    with pytest.raises(ValueError, match="Year must be between 0 and 2100"):
        library.add_book("Test Book", "Test Author", -1)


def test_add_book_year_above_max_raises(library):
    with pytest.raises(ValueError, match="Year must be between 0 and 2100"):
        library.add_book("Test Book", "Test Author", 2101)


def test_add_book_with_year_zero(library):
    book_id = library.add_book("Test Book", "Test Author", 0)
    book = library.get_book(book_id)
    assert book is not None
    assert book.year == 0


def test_add_book_with_year_maximum(library):
    book_id = library.add_book("Test Book", "Test Author", 2100)
    book = library.get_book(book_id)
    assert book is not None
    assert book.year == 2100


def test_add_book_duplicate_raises(library):
    library.add_book("Test Book", "Test Author", 2100)
    with pytest.raises(ValueError, match="Book already exists"):
        library.add_book("Test Book", "Test Author", 2100)
