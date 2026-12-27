def test_return_book_not_borrowed_returns_false(library, book_id):
    assert library.return_book(book_id) is False


def test_return_borrowed_book_returns_true(library, book_id):
    library.borrow_book(book_id)
    assert library.return_book(book_id) is True


def test_return_book_marks_book_available(library, book_id):
    library.borrow_book(book_id)
    library.return_book(book_id)
    assert library.get_book(book_id).is_available is True


def test_return_book_twice_returns_false(library, book_id):
    library.borrow_book(book_id)
    library.return_book(book_id)
    assert library.return_book(book_id) is False


def test_return_book_missing_returns_false(library):
    assert library.return_book(999) is False
