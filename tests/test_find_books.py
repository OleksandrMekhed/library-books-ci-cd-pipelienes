import pytest


@pytest.fixture
def books(library):
    library.add_book("Harry Potter", "J.K. Rowling", 1997)
    library.add_book("The Casual Vacancy", "J.K. Rowling", 2012)
    library.add_book("Test Book", "Test Author", 1840)
    return library


def test_find_books_by_title(books):
    titles = [book.title for book in books.find_books("Potter")]
    assert titles == ["Harry Potter"]


def test_find_books_by_author(books):
    titles = [book.title for book in books.find_books("Rowling")]
    assert titles == ["Harry Potter", "The Casual Vacancy"]


def test_find_books_by_title_lower_case(books):
    titles = [book.title for book in books.find_books("harry")]
    assert titles == ["Harry Potter"]


def test_find_books_by_author_lower_case(books):
    author = [book.author for book in books.find_books("test author")]
    assert author == ["Test Author"]


def test_find_books_no_match_returns_empty(books):
    titles = [book.title for book in books.find_books("New Book")]
    assert titles == []


@pytest.mark.parametrize("text", ["", "   "])
def test_find_books_empty_text_raises(library, text):
    with pytest.raises(ValueError, match="Text cannot be empty"):
        library.find_books(text)
