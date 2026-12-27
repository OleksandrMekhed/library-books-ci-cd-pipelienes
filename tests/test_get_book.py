def test_get_book_missing_returns_none(library):
    assert library.get_book(999) is None
