def test_delete_book_returns_true(library, book_id):
    assert library.delete_book(book_id) is True


def test_delete_book_removes_book(library, book_id):
    library.delete_book(book_id)
    assert library.get_book(book_id) is None


def test_delete_borrowed_book_returns_false(library, book_id):
    library.borrow_book(book_id)
    assert library.delete_book(book_id) is False


def test_delete_borrowed_book_keeps_book(library, book_id):
    library.borrow_book(book_id)
    library.delete_book(book_id)
    assert len(library.list_books()) == 1
    assert library.get_book(book_id) is not None


def test_delete_book_missing_returns_false(library):
    assert library.delete_book(999) is False
