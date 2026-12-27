def test_borrow_book_returns_true(library, book_id):
    assert library.borrow_book(book_id) is True


def test_borrow_book_twice_returns_false(library, book_id):
    library.borrow_book(book_id)
    assert library.borrow_book(book_id) is False


def test_borrow_book_marks_book_unavailable(library, book_id):
    library.borrow_book(book_id)
    assert library.get_book(book_id).is_available is False


def test_borrow_book_missing_returns_false(library):
    assert library.borrow_book(999) is False
