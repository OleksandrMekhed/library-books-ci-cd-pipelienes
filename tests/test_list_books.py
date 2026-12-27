def test_library_starts_empty(library):
    assert library.list_books() == []


def test_list_books_returns_all_books(library):
    library.add_book("Harry Potter", "J.K. Rowling", 1997)
    library.add_book("Book", "Author", 2010)
    library.add_book("Test Book", "tes Author", 2013)
    assert len(library.list_books()) == 3


def test_list_books_ordered_by_id(library):
    library.add_book("Harry Potter", "J.K. Rowling", 1997)
    library.add_book("Book", "Author", 2010)
    library.add_book("Test Book", "tes Author", 2013)
    titles = [book.title for book in library.list_books()]
    assert titles == ["Harry Potter", "Book", "Test Book"]
